<script setup lang="ts">
import { computed, ref } from 'vue'

import { Star } from 'lucide-vue-next'

const props = withDefaults(
  defineProps<{
    modelValue: number
    size?: 4 | 5 | 6 | 8 | 10
    disabled?: boolean
  }>(),
  {
    modelValue: 0,
    size: 5,
    disabled: false,
  },
)

const emits = defineEmits<{
  (e: 'update:modelValue', value: number): void
}>()

const sizeClasses = {
  4: 'w-4 h-4',
  5: 'w-5 h-5',
  6: 'w-6 h-6',
  8: 'w-8 h-8',
  10: 'w-10 h-10',
}

const hoverRating = ref(0)

const displayRating = computed(() => {
  return hoverRating.value > 0 ? hoverRating.value : props.modelValue
})

const starSizeClass = computed(() => {
  return sizeClasses[props.size] || sizeClasses[5]
})

function handleStarClick(i: number) {
  if (props.disabled) return
  emits('update:modelValue', i)
}
</script>

<template>
  <div
    class="relative max-w-fit cursor-pointer"
    @mouseleave="!disabled && (hoverRating = 0)"
  >
    <div class="flex space-x-0.5">
      <Star
        v-for="i in 5"
        :key="i"
        :class="[
          starSizeClass,
          'text-primary/20 transition-colors duration-200',
        ]"
        @mouseenter="!disabled && (hoverRating = i)"
        @click="handleStarClick(i)"
      />
    </div>

    <div
      class="absolute top-0 left-0 overflow-hidden pointer-events-none"
      :style="{ width: `${(displayRating * 100) / 5}%` }"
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
