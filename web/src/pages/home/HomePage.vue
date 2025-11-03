<script setup lang="ts">
import HeroSection from '@/components/HeroSection.vue'
import Text from '@/components/Text.vue'
// Importa el nuevo componente ContentSection
// import ContentSection from '@/components/ContentSection.vue' 
</script>

<template>
  <HeroSection />
  
  <div id="highlight-sections" class="p-4 max-w-6xl mx-auto">
      <Text variant="h2" class="mt-8 mb-6 pb-2">Secciones Destacadas</Text>

      <div class="text-center my-16 p-8 border-2 border-dashed rounded-lg bg-gray-50 dark:bg-gray-700/50">
          <Text variant="h4" class="text-muted-foreground">Recientemente agregados</Text>
          <Text variant="p" class="mt-2 text-muted-foreground">No hay contenido</Text>
      </div>

  </div>
</template>