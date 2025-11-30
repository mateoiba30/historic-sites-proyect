<script setup lang="ts">
import type { SiteConservationStatusEnum } from '@/api/_generated'

defineProps<{
  status: SiteConservationStatusEnum
}>()

const statusClasses: Record<SiteConservationStatusEnum, string> = {
  GOOD: 'bg-emerald-500/20 text-emerald-700 dark:text-emerald-400 border-emerald-500/50',
  REGULAR:
    'bg-amber-500/20 text-amber-700 dark:text-amber-400 border-amber-500/50',
  POOR: 'bg-red-500/20 text-red-700 dark:text-red-400 border-red-500/50',
}

const statusTranslations: Record<SiteConservationStatusEnum, string> = {
  GOOD: 'Buen estado',
  REGULAR: 'Estado regular',
  POOR: 'Mal estado',
}
</script>

<template>
  <span
    :class="[
      'px-1.5 py-0.5 rounded-sm text-xs font-medium border',
      statusClasses[status],
    ]"
  >
    {{ statusTranslations[status] }}
  </span>
</template>
