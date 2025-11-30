<script setup lang="ts">
import type { PaginationMeta } from '@/api/_generated'

import { computed } from 'vue'

import { ArrowLeft, ArrowRight } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'

import Text from './Text.vue'

const props = defineProps<{
  pagination: PaginationMeta
}>()

const emits = defineEmits(['next', 'prev'])

const maxPage = computed(() =>
  Math.ceil(props.pagination.total / props.pagination.per_page),
)
</script>

<template>
  <div v-if="maxPage > 1" class="flex items-center justify-center gap-3">
    <Button
      variant="outline"
      size="sm"
      :disabled="pagination.page === 1"
      @click="emits('prev')"
    >
      <ArrowLeft /> Anterior
    </Button>

    <Text variant="muted-sm">
      Página {{ pagination.page }} de {{ maxPage }}
    </Text>

    <Button
      variant="outline"
      size="sm"
      :disabled="pagination.page === maxPage"
      @click="emits('next')"
    >
      Siguiente <ArrowRight />
    </Button>
  </div>
</template>
