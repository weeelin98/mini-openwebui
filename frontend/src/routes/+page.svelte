<script>
  import { onMount } from 'svelte';

  let backendStatus = '';
  let isLoading = true;
  let error = '';
  let messageText = '';
  let messages = [];
  let isSending = false;
  let chatError = '';

  function getErrorMessage(data, fallback) {
    return typeof data?.detail === 'string' ? data.detail : fallback;
  }

  onMount(async () => {
    try {
      const response = await fetch('http://localhost:8081/health');

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const data = await response.json();
      backendStatus = data.status;
    } catch (caughtError) {
      error = caughtError instanceof Error ? caughtError.message : 'Unable to reach backend';
    } finally {
      isLoading = false;
    }
  });

  async function sendMessage() {
    const trimmedMessage = messageText.trim();
    chatError = '';

    if (!trimmedMessage) {
      chatError = 'Enter a message before sending.';
      return;
    }

    messages = [...messages, { role: 'user', text: trimmedMessage }];
    messageText = '';
    isSending = true;

    try {
      const response = await fetch('http://localhost:8081/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: trimmedMessage })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(getErrorMessage(data, `HTTP ${response.status}`));
      }

      messages = [...messages, { role: 'assistant', text: data.reply }];
    } catch (caughtError) {
      chatError = caughtError instanceof Error ? caughtError.message : 'Unable to send message';
    } finally {
      isSending = false;
    }
  }
</script>

<svelte:head>
  <title>Mini Open WebUI</title>
</svelte:head>

<main>
  <h1>Mini Open WebUI</h1>
  <p>Stage 5 real chat completion is running</p>

  <section aria-label="Backend health">
    <h2>Backend health</h2>

    {#if isLoading}
      <p>Checking backend...</p>
    {:else if error}
      <p class="error">Backend error: {error}</p>
    {:else}
      <p>Backend status: {backendStatus}</p>
    {/if}
  </section>

  <section aria-label="Chat" class="chat">
    <h2>Chat</h2>

    <div class="messages">
      {#if messages.length === 0}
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

    <form on:submit|preventDefault={sendMessage}>
      <input
        aria-label="Message"
        bind:value={messageText}
        disabled={isSending}
        placeholder="Type a message"
      />
      <button disabled={isSending} type="submit">{isSending ? 'Sending...' : 'Send'}</button>
    </form>

    {#if isSending}
      <p>Waiting for assistant...</p>
    {/if}

    {#if chatError}
      <p class="error">Chat error: {chatError}</p>
    {/if}
  </section>
</main>

<style>
  :global(body) {
    margin: 0;
    font-family:
      Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI",
      sans-serif;
    background: #f8fafc;
    color: #111827;
  }

  main {
    min-height: 100vh;
    display: grid;
    place-content: center;
    gap: 16px;
    padding: 24px;
    text-align: center;
  }

  h1 {
    margin: 0;
    font-size: 40px;
    line-height: 1.1;
    font-weight: 700;
  }

  p {
    margin: 0;
    font-size: 18px;
    color: #4b5563;
  }

  section {
    margin-top: 12px;
    display: grid;
    gap: 8px;
  }

  .chat {
    width: min(100%, 560px);
  }

  .messages {
    display: grid;
    gap: 8px;
    min-height: 96px;
    align-content: start;
    text-align: left;
  }

  .messages p {
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 8px;
    background: #ffffff;
  }

  .messages .assistant {
    background: #eef6ff;
    border-color: #bfdbfe;
  }

  form {
    display: flex;
    gap: 8px;
  }

  input {
    min-width: 0;
    flex: 1;
    padding: 10px 12px;
    border: 1px solid #d1d5db;
    border-radius: 6px;
    font: inherit;
  }

  button {
    padding: 10px 14px;
    border: 1px solid #1f2937;
    border-radius: 6px;
    background: #1f2937;
    color: #ffffff;
    font: inherit;
    cursor: pointer;
  }

  button:disabled,
  input:disabled {
    cursor: not-allowed;
    opacity: 0.7;
  }

  h2 {
    margin: 0;
    font-size: 20px;
    line-height: 1.2;
    font-weight: 650;
  }

  .error {
    color: #b91c1c;
  }
</style>
