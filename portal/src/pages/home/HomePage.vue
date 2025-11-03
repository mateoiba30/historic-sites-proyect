<script setup lang="ts">
import HeroSection from '@/components/HeroSection.vue'
import Text from '@/components/Text.vue'
import ContentSection from '@/components/ContentSection.vue'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
</script>

<template>
  <HeroSection />
  
  <div id="highlight-sections" class="p-4 max-w-6xl mx-auto">
      <Text variant="h2" class="mt-8 mb-6 pb-2">Explora Nuestros Sitios</Text>

      <ContentSection 
        title="Más visitados" 
        view-all-route-name="sites.index"
        :view-all-query="{ sort: 'visits' }" 
      />

      <ContentSection 
        title="Mejor puntuados" 
        view-all-route-name="sites.index"
        :view-all-query="{ sort: 'rating' }" 
      />

      <ContentSection 
        v-if="userStore.isAuthenticated"
        title="Favoritos" 
        view-all-route-name="sites.index"
        :view-all-query="{ filter: 'favorites' }"
      />

      <ContentSection 
        title="Recientemente agregados" 
        view-all-route-name="sites.index"
        :view-all-query="{ sort: 'recent' }"
      />
  </div>
</template>