<script setup lang="ts">
import { Button } from '@/components/ui/button'
import { Heart } from 'lucide-vue-next'
import { ref } from 'vue'

const isFavorite = ref(false)
</script>

<template>
  <Button
    variant="ghost"
    :class="['hover:text-rose-400', { 'text-rose-500': isFavorite }]"
    @click="() => (isFavorite = !isFavorite)"
  >
    <Heart :fill="isFavorite ? 'currentColor' : 'none'" />
  </Button>
</template>
