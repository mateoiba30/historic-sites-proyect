<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { computed } from 'vue'

import { RouterLink, useRoute } from 'vue-router'

import { Star } from 'lucide-vue-next'

import { Card, CardContent, CardTitle } from '@/components/ui/card/index'

import Text from './Text.vue'

const route = useRoute()

const props = withDefaults(
  defineProps<{
    site: Site
    variant?: 'compact' | 'detailed'
  }>(),
  {
    variant: 'compact',
  },
)

const conservationStatusLabels: Record<string, string> = {
  GOOD: 'Bueno',
  REGULAR: 'Regular',
  POOR: 'Malo',
}

const conservationStatusColors: Record<string, string> = {
  GOOD: 'bg-green-600 text-white',
  REGULAR: 'bg-yellow-500 text-gray-900',
  POOR: 'bg-red-600 text-white',
}

const displayedTags = computed(() => props.site.tags.slice(0, 5))
</script>

<template>
  <RouterLink
    :to="{
      name: 'sites.show',
      params: { siteId: String(props.site.id) },
      query: route.query,
    }"
    :aria-label="`Ver sitio '${site.name}'`"
  >
    <Card
      class="group w-full h-full overflow-hidden hover:border-primary transition-border duration-300 py-0 gap-0"
    >
      <div class="relative w-full aspect-video bg-muted/50 overflow-hidden">
        <img
          :src="site.cover_image_url"
          :alt="`Imagen de portada de ${site.name}`"
          class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          loading="lazy"
        />
      </div>

      <CardContent class="p-4">
        <CardTitle class="text-lg font-semibold truncate mb-1">
          {{ site.name }}
        </CardTitle>

        <Text variant="muted-sm" class="block mb-2.5 truncate">
          {{ site.city }}, {{ site.province }}
        </Text>

        <!-- Estado de conservación (solo en variant detailed) -->
        <div v-if="variant === 'detailed'" class="mb-2">
          <span
            :class="conservationStatusColors[site.conservation_status]"
            class="inline-block px-2 py-0.5 rounded text-xs font-medium"
          >
            {{ conservationStatusLabels[site.conservation_status] }}
          </span>
        </div>

        <!-- Tags (solo en variant detailed, máximo 5) -->
        <div
          v-if="variant === 'detailed' && displayedTags.length > 0"
          class="flex flex-wrap gap-1 mb-2.5"
        >
          <span
            v-for="tag in displayedTags"
            :key="tag.slug"
            class="inline-block px-2 py-0.5 bg-secondary text-secondary-foreground rounded text-xs"
          >
            {{ tag.name }}
          </span>
        </div>

        <div
          v-if="site.rating_amount > 0"
          class="flex items-center text-sm text-primary"
        >
          <Star class="w-4 h-4 fill-primary me-1" />
          <Text variant="p" class="font-medium">
            {{ site.rating_avg.toFixed(1) }}
          </Text>
          <Text variant="muted-sm" class="ms-1"
            >({{ site.rating_amount }})</Text
          >
        </div>

        <Text v-else variant="muted-sm" class="italic">Sin reseñas</Text>
      </CardContent>
    </Card>
  </RouterLink>
</template>
