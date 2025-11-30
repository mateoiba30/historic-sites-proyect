<script setup lang="ts">
import type { FullReviewStatusEnum } from '@/api/_generated'
import type { HTMLAttributes } from 'vue'

const props = defineProps<{
  status: FullReviewStatusEnum
  class?: HTMLAttributes['class']
}>()

const statusClasses: Record<FullReviewStatusEnum, string> = {
  APPROVED:
    'bg-emerald-500/20 text-emerald-700 dark:text-emerald-400 border-emerald-500/50',
  PENDING:
    'bg-amber-500/20 text-amber-700 dark:text-amber-400 border-amber-500/50',
  REJECTED: 'bg-red-500/20 text-red-700 dark:text-red-400 border-red-500/50',
}

const statusTranslations: Record<FullReviewStatusEnum, string> = {
  APPROVED: 'Aprobada',
  PENDING: 'Pendiente',
  REJECTED: 'Rechazada',
}
</script>

<template>
  <span
    :class="[
      'px-1.5 py-0.5 rounded-sm text-xs font-medium border',
      statusClasses[status],
      props.class,
    ]"
  >
    {{ statusTranslations[status] }}
  </span>
</template>
