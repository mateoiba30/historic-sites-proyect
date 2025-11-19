<script setup lang="ts">
import { Star } from 'lucide-vue-next'

withDefaults(
  defineProps<{
    rating: number
    size?: number
  }>(),
  {
    size: 5,
  },
)
</script>

<template>
  <div class="relative max-w-fit overflow-hidden">
    <div class="space-x-0.5">
      <Star v-for="i in 5" :key="i" :class="`w-${size} h-${size} inline text-primary/20`" />
    </div>
    <div :class="`absolute top-0 overflow-hidden`" :style="`width: ${(rating * 100) / 5}%`">
      <div class="space-x-0.5 w-max">
        <Star
          v-for="i in 5"
          :key="i"
          :class="`w-${size} h-${size}`"
          class="inline fill-amber-500 text-amber-500"
        />
      </div>
    </div>
  </div>
</template>
