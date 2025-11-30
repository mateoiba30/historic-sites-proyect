<script setup lang="ts">
import type { HTMLAttributes } from 'vue'

import { Spinner } from '@/components/ui/spinner'

import Text from './Text.vue'

const props = defineProps<{
  class?: HTMLAttributes['class']
}>()
</script>

<template>
  <div
    :class="['flex justify-center items-center gap-2 flex-row', props.class]"
  >
    <Spinner />
    <Text variant="muted">Cargando...</Text>
  </div>
</template>
