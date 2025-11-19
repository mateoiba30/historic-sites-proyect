<script setup lang="ts">
import type { HTMLAttributes } from 'vue'
import Text from './Text.vue'
import { Spinner } from './ui/spinner'

const props = defineProps<{
  class?: HTMLAttributes['class']
}>()
</script>

<template>
  <div :class="['flex justify-center items-center gap-2 flex-row', props.class]">
    <Spinner />
    <Text variant="muted">Cargando...</Text>
  </div>
</template>
