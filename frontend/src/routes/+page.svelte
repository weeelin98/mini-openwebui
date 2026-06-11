<script>
  import { onMount } from 'svelte';

  const API_BASE_URL = 'http://localhost:8081';

  let backendStatus = '';
  let isLoading = true;
  let error = '';
  let currentUser = null;
  let authMode = 'login';
  let username = '';
  let password = '';
  let authError = '';
  let isCheckingAuth = true;
  let isSubmittingAuth = false;
  let isLoggingOut = false;
  let activeView = 'chat';
  let conversations = [];
  let selectedConversationId = '';
  let messages = [];
  let messageText = '';
  let isCreatingConversation = false;
  let isLoadingMessages = false;
  let isSending = false;
  let chatError = '';
  let conversationError = '';
  let useStreaming = true;
  let documents = [];
  let selectedDocumentFile = null;
  let documentError = '';
  let documentSuccess = '';
  let isLoadingDocuments = false;
  let isUploadingDocument = false;
  let usedChunks = [];
  let modelSettings = {
    api_base_url: '',
    api_key: '',
    model_name: ''
  };
  let savedApiKeySet = false;
  let settingsError = '';
  let settingsSuccess = '';
  let isLoadingSettings = false;
  let isSavingSettings = false;
  let isTestingConnection = false;

  function getErrorMessage(data, fallback) {
    return typeof data?.detail === 'string' ? data.detail : fallback;
  }

  async function readError(response) {
    try {
      const data = await response.json();
      return getErrorMessage(data, `HTTP ${response.status}`);
    } catch {
      return `HTTP ${response.status}`;
    }
  }

  async function requestJson(path, options = {}) {
    const { headers, ...fetchOptions } = options;
    const response = await fetch(`${API_BASE_URL}${path}`, {
      ...fetchOptions,
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...(headers ?? {})
      }
    });

    if (!response.ok) {
      const requestError = new Error(await readError(response));
      requestError.status = response.status;
      throw requestError;
    }

    return response.json();
  }

  function appendToLastAssistantMessage(chunk) {
    messages = messages.map((message, index) =>
      index === messages.length - 1 ? { ...message, text: message.text + chunk } : message
    );
  }

  function removeEmptyAssistantPlaceholder() {
    const lastMessage = messages[messages.length - 1];

    if (lastMessage?.role === 'assistant' && !lastMessage.text) {
      messages = messages.slice(0, -1);
    }
  }

  function resetChatState() {
    conversations = [];
    selectedConversationId = '';
    messages = [];
    messageText = '';
    chatError = '';
    conversationError = '';
    usedChunks = [];
  }

  function resetDocumentState() {
    documents = [];
    selectedDocumentFile = null;
    documentError = '';
    documentSuccess = '';
  }

  function resetSettingsState() {
    activeView = 'chat';
    modelSettings = {
      api_base_url: '',
      api_key: '',
      model_name: ''
    };
    savedApiKeySet = false;
    settingsError = '';
    settingsSuccess = '';
  }

  function toMessageView(message) {
    return {
      role: message.role,
      text: message.content
    };
  }

  function formatDate(value) {
    return new Date(value).toLocaleString();
  }

  function switchAuthMode(nextMode) {
    authMode = nextMode;
    authError = '';
  }

  function switchView(nextView) {
    activeView = nextView;
    chatError = '';
    documentError = '';
    documentSuccess = '';
    settingsError = '';
    settingsSuccess = '';
  }

  onMount(() => {
    checkBackendHealth();
    loadCurrentUser();
  });

  async function checkBackendHealth() {
    try {
      const data = await requestJson('/health');
      backendStatus = data.status;
    } catch (caughtError) {
      error = caughtError instanceof Error ? caughtError.message : 'Unable to reach backend';
    } finally {
      isLoading = false;
    }
  }

  async function loadCurrentUser() {
    isCheckingAuth = true;
    authError = '';

    try {
      currentUser = await requestJson('/api/me');
      await loadModelSettings();
      await loadDocuments();
      await loadConversations();
    } catch (caughtError) {
      currentUser = null;
      resetChatState();
      resetDocumentState();
      resetSettingsState();

      if (caughtError?.status !== 401) {
        authError = caughtError instanceof Error ? caughtError.message : 'Unable to check session';
      }
    } finally {
      isCheckingAuth = false;
    }
  }

  async function submitAuth() {
    const cleanUsername = username.trim();
    authError = '';

    if (!cleanUsername || !password) {
      authError = 'Username and password are required.';
      return;
    }

    isSubmittingAuth = true;

    try {
      const path = authMode === 'login' ? '/api/auth/login' : '/api/auth/register';
      currentUser = await requestJson(path, {
        method: 'POST',
        body: JSON.stringify({ username: cleanUsername, password })
      });
      username = '';
      password = '';
      await loadModelSettings();
      await loadDocuments();
      await loadConversations();
    } catch (caughtError) {
      authError = caughtError instanceof Error ? caughtError.message : 'Authentication failed';
    } finally {
      isSubmittingAuth = false;
    }
  }

  async function logout() {
    isLoggingOut = true;
    authError = '';

    try {
      await requestJson('/api/auth/logout', { method: 'POST' });
    } catch (caughtError) {
      authError = caughtError instanceof Error ? caughtError.message : 'Unable to log out';
    } finally {
      currentUser = null;
      resetChatState();
      resetDocumentState();
      resetSettingsState();
      isLoggingOut = false;
    }
  }

  async function loadDocuments() {
    if (!currentUser) {
      return;
    }

    isLoadingDocuments = true;
    documentError = '';

    try {
      documents = await requestJson('/api/documents');
    } catch (caughtError) {
      documentError =
        caughtError instanceof Error ? caughtError.message : 'Unable to load documents';
    } finally {
      isLoadingDocuments = false;
    }
  }

  function handleDocumentFileChange(event) {
    selectedDocumentFile = event.currentTarget.files?.[0] ?? null;
    documentError = '';
    documentSuccess = '';
  }

  async function uploadDocument() {
    documentError = '';
    documentSuccess = '';

    if (!selectedDocumentFile) {
      documentError = 'Choose a .txt file first.';
      return;
    }

    if (!selectedDocumentFile.name.toLowerCase().endsWith('.txt')) {
      documentError = 'Only .txt files are supported.';
      return;
    }

    isUploadingDocument = true;

    try {
      const content = await selectedDocumentFile.text();
      const document = await requestJson('/api/documents', {
        method: 'POST',
        body: JSON.stringify({
          filename: selectedDocumentFile.name,
          content
        })
      });
      documents = [document, ...documents];
      selectedDocumentFile = null;
      documentSuccess = `Uploaded ${document.filename} with ${document.chunk_count} chunks.`;
    } catch (caughtError) {
      documentError =
        caughtError instanceof Error ? caughtError.message : 'Unable to upload document';
    } finally {
      isUploadingDocument = false;
    }
  }

  async function searchContextChunks(message) {
    const data = await requestJson('/api/rag/search', {
      method: 'POST',
      body: JSON.stringify({ query: message })
    });

    return data.chunks ?? [];
  }

  async function loadModelSettings() {
    if (!currentUser) {
      return;
    }

    isLoadingSettings = true;
    settingsError = '';

    try {
      const data = await requestJson('/api/settings/model');
      modelSettings = {
        api_base_url: data.api_base_url,
        api_key: '',
        model_name: data.model_name
      };
      savedApiKeySet = data.api_key_set;
    } catch (caughtError) {
      settingsError =
        caughtError instanceof Error ? caughtError.message : 'Unable to load model settings';
    } finally {
      isLoadingSettings = false;
    }
  }

  async function saveModelSettings() {
    settingsError = '';
    settingsSuccess = '';
    isSavingSettings = true;

    try {
      const data = await requestJson('/api/settings/model', {
        method: 'POST',
        body: JSON.stringify(modelSettings)
      });
      modelSettings = {
        api_base_url: data.api_base_url,
        api_key: '',
        model_name: data.model_name
      };
      savedApiKeySet = data.api_key_set;
      settingsSuccess = 'Model settings saved.';
      return true;
    } catch (caughtError) {
      settingsError =
        caughtError instanceof Error ? caughtError.message : 'Unable to save model settings';
      return false;
    } finally {
      isSavingSettings = false;
    }
  }

  async function testConnection() {
    const saved = await saveModelSettings();

    if (!saved) {
      return;
    }

    isTestingConnection = true;
    settingsError = '';

    try {
      const data = await requestJson('/api/settings/model/test', { method: 'POST' });
      settingsSuccess = `Connection test succeeded for ${data.model}.`;
    } catch (caughtError) {
      settingsError =
        caughtError instanceof Error ? caughtError.message : 'Connection test failed';
    } finally {
      isTestingConnection = false;
    }
  }

  async function loadConversations() {
    if (!currentUser) {
      return;
    }

    conversationError = '';

    try {
      conversations = await requestJson('/api/conversations');

      if (conversations.length === 0) {
        selectedConversationId = '';
        messages = [];
        return;
      }

      const selectedStillExists = conversations.some(
        (conversation) => conversation.id === selectedConversationId
      );
      const conversationId = selectedStillExists ? selectedConversationId : conversations[0].id;

      await selectConversation(conversationId);
    } catch (caughtError) {
      conversationError =
        caughtError instanceof Error ? caughtError.message : 'Unable to load conversations';
    }
  }

  async function createConversation() {
    if (!currentUser) {
      authError = 'Log in before creating a conversation.';
      return '';
    }

    isCreatingConversation = true;
    conversationError = '';

    try {
      const conversation = await requestJson('/api/conversations', {
        method: 'POST',
        body: JSON.stringify({ title: 'New conversation' })
      });
      conversations = [conversation, ...conversations];
      await selectConversation(conversation.id);
      return conversation.id;
    } catch (caughtError) {
      conversationError =
        caughtError instanceof Error ? caughtError.message : 'Unable to create conversation';
      return '';
    } finally {
      isCreatingConversation = false;
    }
  }

  async function selectConversation(conversationId) {
    selectedConversationId = conversationId;
    await loadMessages(conversationId);
  }

  async function loadMessages(conversationId) {
    isLoadingMessages = true;
    chatError = '';

    try {
      const loadedMessages = await requestJson(`/api/conversations/${conversationId}/messages`);
      messages = loadedMessages.map(toMessageView);
    } catch (caughtError) {
      chatError = caughtError instanceof Error ? caughtError.message : 'Unable to load messages';
    } finally {
      isLoadingMessages = false;
    }
  }

  async function ensureConversation() {
    if (selectedConversationId) {
      return selectedConversationId;
    }

    return createConversation();
  }

  async function sendMessage() {
    const trimmedMessage = messageText.trim();
    chatError = '';

    if (!trimmedMessage) {
      chatError = 'Enter a message before sending.';
      return;
    }

    const conversationId = await ensureConversation();

    if (!conversationId) {
      return;
    }

    usedChunks = [];
    messages = [...messages, { role: 'user', text: trimmedMessage }];
    messageText = '';
    isSending = true;

    try {
      if (useStreaming) {
        await sendStreamingMessage(trimmedMessage, conversationId);
      } else {
        await sendNormalMessage(trimmedMessage, conversationId);
      }

      await loadMessages(conversationId);
      await loadConversations();
      selectedConversationId = conversationId;
    } catch (caughtError) {
      removeEmptyAssistantPlaceholder();
      chatError = caughtError instanceof Error ? caughtError.message : 'Unable to send message';
    } finally {
      isSending = false;
    }
  }

  async function sendNormalMessage(message, conversationId) {
    const data = await requestJson('/api/chat', {
      method: 'POST',
      body: JSON.stringify({ message, conversation_id: conversationId })
    });

    messages = [...messages, { role: 'assistant', text: data.reply }];
    usedChunks = data.chunks ?? [];
  }

  async function sendStreamingMessage(message, conversationId) {
    usedChunks = await searchContextChunks(message);
    messages = [...messages, { role: 'assistant', text: '' }];

    const response = await fetch(`${API_BASE_URL}/api/chat/stream`, {
      method: 'POST',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ message, conversation_id: conversationId })
    });

    if (!response.ok) {
      throw new Error(await readError(response));
    }

    if (!response.body) {
      throw new Error('Streaming response was empty');
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();

    while (true) {
      const { value, done } = await reader.read();

      if (done) {
        break;
      }

      appendToLastAssistantMessage(decoder.decode(value, { stream: true }));
    }

    appendToLastAssistantMessage(decoder.decode());
  }
</script>

<svelte:head>
  <title>Mini Open WebUI</title>
</svelte:head>

{#if isCheckingAuth}
  <main class="auth-page">
    <section class="auth-panel" aria-label="Session status">
      <h1>Mini Open WebUI</h1>
      <p>Stage 10 simple RAG is running</p>
      <p>Checking session...</p>
    </section>
  </main>
{:else if !currentUser}
  <main class="auth-page">
    <section class="auth-panel" aria-label="Authentication">
      <div class="auth-heading">
        <h1>Mini Open WebUI</h1>
        <p>Stage 10 simple RAG is running</p>
      </div>

      <div class="health">
        {#if isLoading}
          <span>Checking backend...</span>
        {:else if error}
          <span class="error">Backend error: {error}</span>
        {:else}
          <span>Backend status: {backendStatus}</span>
        {/if}
      </div>

      <div class="auth-tabs" aria-label="Authentication mode">
        <button
          class:active={authMode === 'login'}
          on:click={() => switchAuthMode('login')}
          type="button"
        >
          Login
        </button>
        <button
          class:active={authMode === 'register'}
          on:click={() => switchAuthMode('register')}
          type="button"
        >
          Register
        </button>
      </div>

      <form class="auth-form" on:submit|preventDefault={submitAuth}>
        <label>
          Username
          <input
            autocomplete="username"
            bind:value={username}
            disabled={isSubmittingAuth}
            placeholder="wei"
          />
        </label>
        <label>
          Password
          <input
            autocomplete={authMode === 'login' ? 'current-password' : 'new-password'}
            bind:value={password}
            disabled={isSubmittingAuth}
            placeholder="password"
            type="password"
          />
        </label>
        <button disabled={isSubmittingAuth} type="submit">
          {isSubmittingAuth ? 'Working...' : authMode === 'login' ? 'Login' : 'Register'}
        </button>
      </form>

      {#if authError}
        <p class="error">Auth error: {authError}</p>
      {/if}
    </section>
  </main>
{:else}
  <main class="app">
    <aside>
      <div class="sidebar-header">
        <h1>Mini Open WebUI</h1>
        <button disabled={isCreatingConversation} on:click={createConversation} type="button">
          New
        </button>
      </div>

      <div class="user-summary">
        <span>Signed in as {currentUser.username}</span>
        <button disabled={isLoggingOut} on:click={logout} type="button">
          {isLoggingOut ? 'Logging out...' : 'Logout'}
        </button>
      </div>

      <nav class="view-nav" aria-label="Main views">
        <button
          class:active={activeView === 'chat'}
          on:click={() => switchView('chat')}
          type="button"
        >
          Chat
        </button>
        <button
          class:active={activeView === 'documents'}
          on:click={() => switchView('documents')}
          type="button"
        >
          Docs
        </button>
        <button
          class:active={activeView === 'settings'}
          on:click={() => switchView('settings')}
          type="button"
        >
          Settings
        </button>
      </nav>

      {#if authError}
        <p class="error">Auth error: {authError}</p>
      {/if}

      {#if conversationError}
        <p class="error">Conversation error: {conversationError}</p>
      {/if}

      <div class="conversation-list">
        {#if conversations.length === 0}
          <p>No conversations yet.</p>
        {:else}
          {#each conversations as conversation}
            <button
              class="conversation-button"
              class:selected={conversation.id === selectedConversationId}
              on:click={() => selectConversation(conversation.id)}
              type="button"
            >
              <span>{conversation.title}</span>
              <small>{formatDate(conversation.created_at)}</small>
            </button>
          {/each}
        {/if}
      </div>
    </aside>

    <section
      class="workspace"
      aria-label={activeView === 'chat' ? 'Chat workspace' : activeView === 'documents' ? 'Documents' : 'Settings'}
    >
      {#if activeView === 'chat'}
        <header>
          <div>
            <h2>Chat</h2>
            <p>Stage 10 simple RAG is running</p>
          </div>

          <div class="health">
            {#if isLoading}
              <span>Checking backend...</span>
            {:else if error}
              <span class="error">Backend error: {error}</span>
            {:else}
              <span>Backend status: {backendStatus}</span>
            {/if}
          </div>
        </header>

        <div class="messages">
          {#if isLoadingMessages}
            <p>Loading messages...</p>
          {:else if messages.length === 0}
            <p>No messages yet.</p>
          {:else}
            {#each messages as message}
              <p class:assistant={message.role === 'assistant'}>
                <strong>{message.role === 'user' ? 'You' : 'Assistant'}:</strong>
                {message.text}
              </p>
            {/each}
          {/if}
        </div>

        <section class="context-panel" aria-label="Retrieved context">
          <h3>Retrieved context</h3>
          {#if usedChunks.length === 0}
            <p>No document chunks used for the latest response.</p>
          {:else}
            <div class="chunk-list">
              {#each usedChunks as chunk}
                <article class="chunk">
                  <strong>{chunk.filename} chunk {chunk.chunk_index + 1}</strong>
                  <small>Score: {chunk.score}</small>
                  <p>{chunk.content}</p>
                </article>
              {/each}
            </div>
          {/if}
        </section>

        <form on:submit|preventDefault={sendMessage}>
          <input
            aria-label="Message"
            bind:value={messageText}
            disabled={isSending}
            placeholder="Type a message"
          />
          <button disabled={isSending} type="submit">{isSending ? 'Sending...' : 'Send'}</button>
        </form>

        <label class="inline-choice">
          <input bind:checked={useStreaming} disabled={isSending} type="checkbox" />
          Streaming mode
        </label>

        {#if isSending}
          <p>{useStreaming ? 'Streaming assistant...' : 'Waiting for assistant...'}</p>
        {/if}

        {#if chatError}
          <p class="error">Chat error: {chatError}</p>
        {/if}
      {:else if activeView === 'documents'}
        <header>
          <div>
            <h2>Documents</h2>
            <p>Upload .txt files for keyword-based RAG context.</p>
          </div>

          <div class="health">
            {#if isLoadingDocuments}
              <span>Loading documents...</span>
            {:else}
              <span>{documents.length} uploaded</span>
            {/if}
          </div>
        </header>

        <section class="upload-panel" aria-label="Document upload">
          <input accept=".txt,text/plain" on:change={handleDocumentFileChange} type="file" />
          <button disabled={isUploadingDocument} on:click={uploadDocument} type="button">
            {isUploadingDocument ? 'Uploading...' : 'Upload .txt'}
          </button>
        </section>

        {#if documentSuccess}
          <p class="success">{documentSuccess}</p>
        {/if}

        {#if documentError}
          <p class="error">Document error: {documentError}</p>
        {/if}

        <div class="document-list">
          {#if documents.length === 0}
            <p>No documents uploaded yet.</p>
          {:else}
            {#each documents as document}
              <article class="document-item">
                <strong>{document.filename}</strong>
                <span>{document.chunk_count} chunks</span>
                <small>{formatDate(document.created_at)}</small>
              </article>
            {/each}
          {/if}
        </div>
      {:else}
        <header>
          <div>
            <h2>Settings</h2>
            <p>Model configuration is saved in local SQLite for learning.</p>
          </div>

          <div class="health">
            {#if isLoadingSettings}
              <span>Loading settings...</span>
            {:else if savedApiKeySet}
              <span>API key saved</span>
            {:else}
              <span>No API key saved</span>
            {/if}
          </div>
        </header>

        <form class="settings-form" on:submit|preventDefault={saveModelSettings}>
          <label>
            API Base URL
            <input
              bind:value={modelSettings.api_base_url}
              disabled={isSavingSettings || isTestingConnection}
              placeholder="https://api.openai.com/v1"
            />
          </label>

          <label>
            API Key
            <input
              autocomplete="off"
              bind:value={modelSettings.api_key}
              disabled={isSavingSettings || isTestingConnection}
              placeholder={savedApiKeySet ? 'Saved key exists; leave blank to keep it' : 'sk-...'}
              type="password"
            />
          </label>

          <label>
            Model Name
            <input
              bind:value={modelSettings.model_name}
              disabled={isSavingSettings || isTestingConnection}
              placeholder="gpt-4.1-mini"
            />
          </label>

          <div class="settings-actions">
            <button disabled={isSavingSettings || isTestingConnection} type="submit">
              {isSavingSettings ? 'Saving...' : 'Save'}
            </button>
            <button
              disabled={isSavingSettings || isTestingConnection}
              on:click={testConnection}
              type="button"
            >
              {isTestingConnection ? 'Testing...' : 'Test connection'}
            </button>
          </div>
        </form>

        {#if settingsSuccess}
          <p class="success">{settingsSuccess}</p>
        {/if}

        {#if settingsError}
          <p class="error">Settings error: {settingsError}</p>
        {/if}
      {/if}
    </section>
  </main>
{/if}

<style>
  :global(body) {
    margin: 0;
    font-family:
      Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI",
      sans-serif;
    background: #f8fafc;
    color: #111827;
  }

  .auth-page {
    min-height: 100vh;
    display: grid;
    place-items: center;
    padding: 24px;
  }

  .auth-panel {
    display: grid;
    gap: 18px;
    width: min(100%, 420px);
    padding: 24px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #ffffff;
  }

  .auth-heading {
    display: grid;
    gap: 6px;
  }

  .auth-tabs {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
  }

  .auth-tabs button {
    border-color: #d1d5db;
    background: #ffffff;
    color: #111827;
  }

  .auth-tabs button.active {
    border-color: #1f2937;
    background: #1f2937;
    color: #ffffff;
  }

  .auth-form {
    display: grid;
    gap: 12px;
  }

  .auth-form label {
    display: grid;
    gap: 6px;
    color: #374151;
  }

  .auth-form input {
    width: 100%;
    box-sizing: border-box;
  }

  .app {
    min-height: 100vh;
    display: grid;
    grid-template-columns: minmax(220px, 300px) minmax(0, 1fr);
  }

  aside {
    display: grid;
    grid-template-rows: auto auto auto auto 1fr;
    gap: 14px;
    padding: 18px;
    border-right: 1px solid #d1d5db;
    background: #ffffff;
  }

  .sidebar-header,
  .user-summary {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }

  .user-summary {
    padding-block: 10px;
    border-block: 1px solid #e5e7eb;
    color: #4b5563;
  }

  .view-nav {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 8px;
  }

  .view-nav button {
    border-color: #d1d5db;
    background: #ffffff;
    color: #111827;
  }

  .view-nav button.active {
    border-color: #1f2937;
    background: #1f2937;
    color: #ffffff;
  }

  h1,
  h2,
  p {
    margin: 0;
  }

  h1 {
    font-size: 20px;
    line-height: 1.2;
  }

  h2 {
    font-size: 24px;
    line-height: 1.2;
  }

  h3 {
    margin: 0;
    font-size: 16px;
    line-height: 1.2;
  }

  p,
  span,
  small,
  label,
  button,
  input {
    font: inherit;
  }

  .conversation-list {
    display: grid;
    align-content: start;
    gap: 8px;
    overflow: auto;
  }

  .conversation-button {
    display: grid;
    gap: 4px;
    width: 100%;
    padding: 10px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #ffffff;
    color: #111827;
    text-align: left;
    cursor: pointer;
  }

  .conversation-button.selected {
    border-color: #2563eb;
    background: #eff6ff;
  }

  small {
    color: #6b7280;
    font-size: 12px;
  }

  .workspace {
    display: grid;
    grid-template-rows: auto minmax(0, 1fr) auto auto auto auto;
    gap: 14px;
    min-width: 0;
    padding: 24px;
  }

  header {
    display: flex;
    align-items: start;
    justify-content: space-between;
    gap: 16px;
  }

  .health {
    color: #4b5563;
    text-align: right;
  }

  .messages {
    display: grid;
    align-content: start;
    gap: 8px;
    min-height: 240px;
    overflow: auto;
  }

  .messages p {
    max-width: 760px;
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #ffffff;
    color: #4b5563;
  }

  .messages .assistant {
    background: #eef6ff;
    border-color: #bfdbfe;
  }

  .context-panel {
    display: grid;
    gap: 8px;
    max-width: 860px;
    padding-block: 4px;
  }

  .context-panel > p {
    color: #6b7280;
  }

  .chunk-list {
    display: grid;
    gap: 8px;
  }

  .chunk,
  .document-item {
    display: grid;
    gap: 4px;
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #ffffff;
  }

  .chunk p {
    color: #4b5563;
  }

  .upload-panel {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }

  .document-list {
    display: grid;
    align-content: start;
    gap: 8px;
    max-width: 680px;
  }

  form:not(.auth-form):not(.settings-form) {
    display: flex;
    gap: 8px;
  }

  form:not(.auth-form):not(.settings-form) input {
    min-width: 0;
    flex: 1;
  }

  .settings-form {
    display: grid;
    gap: 14px;
    max-width: 680px;
  }

  .settings-form label {
    display: grid;
    gap: 6px;
    color: #374151;
  }

  .settings-actions {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }

  input {
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 6px;
  }

  button {
    padding: 10px 14px;
    border: 1px solid #1f2937;
    border-radius: 6px;
    background: #1f2937;
    color: #ffffff;
    cursor: pointer;
  }

  .sidebar-header button,
  .user-summary button {
    padding-inline: 12px;
  }

  .user-summary button {
    border-color: #d1d5db;
    background: #ffffff;
    color: #111827;
  }

  button:disabled,
  input:disabled {
    cursor: not-allowed;
    opacity: 0.7;
  }

  .inline-choice {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: #4b5563;
  }

  .inline-choice input {
    flex: 0 0 auto;
  }

  .error {
    color: #b91c1c;
  }

  .success {
    color: #047857;
  }

  @media (max-width: 760px) {
    .app {
      grid-template-columns: 1fr;
    }

    aside {
      border-right: 0;
      border-bottom: 1px solid #d1d5db;
    }

    header {
      display: grid;
    }

    .health {
      text-align: left;
    }
  }
</style>
