<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { computed } from 'vue'

import { useGetAllReviewsQuery } from '@/api/reviews'
import { useRouteParams } from '@/composables/useRouteParams'
import Pagination from '../Pagination.vue'
import SimpleLoader from '../SimpleLoader.vue'
import Text from '../Text.vue'
import ReviewCard from './ReviewCard.vue'

const props = defineProps<{
  site: Site
}>()

const page = useRouteParams('currentPage', '1', {
  transform: (v) => parseInt(v, 10),
})

const { isLoading, isError, data } = useGetAllReviewsQuery(
  props.site.id,
  computed(() => ({
    siteId: props.site.id,
    page: page.value,
    perPage: 10,
  })),
)
</script>

<template>
  <SimpleLoader v-if="isLoading" class="py-12" />

  <Text v-else-if="isError || !data" variant="muted" class="pt-8 pb-4">
    Ocurrió un error al cargar las reseñas. Por favor, inténtelo de nuevo más
    tarde
  </Text>

  <div v-else-if="data.data.length === 0">
    <Text variant="muted">Aún no hay reseñas para este sitio.</Text>
  </div>

  <!-- Listado de Reseñas -->
  <div v-else class="space-y-4">
    <ReviewCard v-for="review in data.data" :review :key="review.id" />
    <Pagination
      v-if="data"
      :pagination="data.meta"
      @prev="page--"
      @next="page++"
    />
  </div>
</template>
