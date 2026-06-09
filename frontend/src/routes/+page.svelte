<script>
  import { onMount } from 'svelte';

  let backendStatus = '';
  let isLoading = true;
  let error = '';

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
</script>

<svelte:head>
  <title>Mini Open WebUI</title>
</svelte:head>

<main>
  <h1>Mini Open WebUI</h1>
  <p>Stage 3 frontend is connected</p>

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
    gap: 12px;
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
