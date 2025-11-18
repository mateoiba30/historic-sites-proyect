<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink } from 'vue-router'
import { Star, MapPin } from 'lucide-vue-next'
import type { Review } from '@/api/_generated'
import { Card, CardContent } from '@/components/ui/card'
import Text from '@/components/Text.vue'
import { useGetSiteById } from '@/api/sites'

const props = defineProps<{
  review: Review
}>()

// Obtener información del sitio
const { data: site } = useGetSiteById(props.review.site_id)

const formattedDate = computed(() => {
  return new Date(props.review.inserted_at).toLocaleDateString('es-AR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  })
})
</script>

<template>
  <Card>
    <CardContent class="pt-6">
      <!-- Información del sitio -->
      <div class="mb-4">
        <RouterLink
          v-if="site"
          :to="{ name: 'sites.show', params: { siteId: review.site_id } }"
          class="group"
        >
          <h3 class="text-lg font-semibold text-foreground group-hover:text-primary transition-colors">
            {{ site.name }}
          </h3>
          <div class="flex items-center gap-1 text-muted-foreground text-sm mt-1">
            <MapPin class="w-4 h-4" />
            <span>{{ site.city }}, {{ site.province }}</span>
          </div>
        </RouterLink>
        <div v-else class="animate-pulse">
          <div class="h-6 bg-muted rounded w-3/4 mb-2"></div>
          <div class="h-4 bg-muted rounded w-1/2"></div>
        </div>
      </div>

      <!-- Rating y fecha -->
      <div class="flex items-center justify-between mb-3">
        <div class="flex items-center gap-1">
          <Star
            v-for="i in 5"
            :key="i"
            :class="[
              'w-5 h-5',
              i <= review.rating ? 'fill-yellow-400 text-yellow-400' : 'text-muted-foreground',
            ]"
          />
          <span class="ml-2 text-sm font-medium">{{ review.rating }}/5</span>
        </div>
        <Text variant="muted-sm">{{ formattedDate }}</Text>
      </div>

      <!-- Comentario -->
      <p v-if="review.comment" class="text-foreground">
        {{ review.comment }}
      </p>
      <Text v-else variant="muted-sm" class="italic"> Sin comentario </Text>
    </CardContent>
  </Card>
</template>
