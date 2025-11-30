<template>
  <div class="min-h-screen bg-background text-foreground py-16 px-4">
    <div class="max-w-3xl mx-auto text-center">
      <!-- Ícono -->
      <div class="flex justify-center mb-10">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          width="72"
          height="72"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
          class="stroke-white opacity-90"
        >
          <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" />
          <path d="M9 12l2 2 4-4" />
        </svg>
      </div>

      <!-- Título estilo /home -->
      <h1 class="text-4xl font-semibold tracking-tight mb-4">
        Portal en Mantenimiento
      </h1>

      <!-- Mensaje -->
      <p
        class="text-muted-foreground text-lg leading-relaxed mb-10 whitespace-pre-wrap"
      >
        {{ message }}
      </p>

      <!-- Caja estilo bg-card -->
      <div class="bg-card border border-border rounded-xl px-8 py-10 shadow-md">
        <p class="text-muted-foreground text-base">
          Estamos trabajando para mejorar su experiencia. <br />
          <span class="text-primary font-medium">Vuelva pronto.</span>
        </p>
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
/* Si no usás Tailwind tokens (bg-background, bg-card, etc)
   podés definirlos acá para hacer match exacto */
:root {
  --background: #0d0d0f;
  --card: #1a1a1d;
  --border: rgba(255, 255, 255, 0.08);
  --foreground: #f5f5f7;
  --muted-foreground: #9b9ba3;
  --primary: #9f7aea;
}

.bg-background {
  background: var(--background);
}
.bg-card {
  background: var(--card);
}
.border-border {
  border-color: var(--border);
}
.text-foreground {
  color: var(--foreground);
}
.text-muted-foreground {
  color: var(--muted-foreground);
}
.text-primary {
  color: var(--primary);
}
</style>
