<template>
  <div class="maintenance-container">
    <div class="maintenance-content">
      <div class="maintenance-icon">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          width="64"
          height="64"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
          <path d="M9 12l2 2 4-4" />
        </svg>
      </div>
      <h1 class="maintenance-title">Portal en Mantenimiento</h1>
      <p class="maintenance-message">{{ message }}</p>
      <div class="maintenance-footer">
        <p class="maintenance-note">Estamos trabajando para mejorar su experiencia. Vuelva pronto.</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  message: string
}>()
</script>

<style scoped>
.maintenance-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 2rem;
}

.maintenance-content {
  background: white;
  border-radius: 16px;
  padding: 3rem 2.5rem;
  max-width: 800px;
  width: 100%;
  text-align: center;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
}

.maintenance-icon {
  color: #667eea;
  margin-bottom: 1.5rem;
  display: flex;
  justify-content: center;
}

.maintenance-title {
  font-size: 2rem;
  font-weight: 700;
  color: #1a202c;
  margin-bottom: 1rem;
}

.maintenance-message {
  font-size: 1.125rem;
  color: #4a5568;
  line-height: 1.6;
  margin-bottom: 2rem;
  word-wrap: break-word;
  word-break: break-word;
  overflow-wrap: break-word;
  white-space: pre-wrap;
  min-height: 3rem;
  max-width: 100%;
  padding: 0 0.5rem;
}

.maintenance-footer {
  border-top: 1px solid #e2e8f0;
  padding-top: 1.5rem;
  margin-top: 2rem;
}

.maintenance-note {
  font-size: 0.875rem;
  color: #718096;
  margin: 0;
}
</style>

