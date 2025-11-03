<!-- src/views/PlaygroundView.vue -->
<script setup lang="ts">
import SiteCard from '@/components/SiteCard.vue'

const fakeSite = {
  id: 1,
  name: 'Casa Rosada',
  coverImageUrl: 'https://upload.wikimedia.org/wikipedia/commons/3/3d/Casa_Rosada_Buenos_Aires.jpg',
  city: 'Buenos Aires',
  province: 'Buenos Aires',
  rating: 4.6
}
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-background p-10">
    <div class="max-w-sm w-full">
      <SiteCard :site="fakeSite" />
    </div>
  </div>
</template>
