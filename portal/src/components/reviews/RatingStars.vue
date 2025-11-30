<script setup lang="ts">
import { computed } from 'vue'

import { Star } from 'lucide-vue-next'

const props = withDefaults(
  defineProps<{
    rating: number
    size?: 4 | 5 | 6 | 8 | 10
  }>(),
  {
    size: 5,
  },
)

const sizeClasses = {
  4: 'w-4 h-4',
  5: 'w-5 h-5',
  6: 'w-6 h-6',
  8: 'w-8 h-8',
  10: 'w-10 h-10',
}

const starSizeClass = computed(() => {
  return sizeClasses[props.size] || sizeClasses[5]
})
</script>

<template>
  <div class="relative max-w-fit overflow-hidden">
    <div class="flex space-x-0.5">
      <Star
        v-for="i in 5"
        :key="i"
        :class="[starSizeClass, 'text-primary/20']"
      />
    </div>
    <div
      :class="`absolute top-0 overflow-hidden`"
      :style="`width: ${(rating * 100) / 5}%`"
    >
      <div class="flex space-x-0.5 w-max">
        <Star
          v-for="i in 5"
          :key="i"
          :class="[starSizeClass, 'fill-amber-500 text-amber-500']"
        />
      </div>
    </div>
  </div>
</template>
