<script setup lang="ts">
import type { Site } from '@/api/_generated'

import Text from '@/components/Text.vue'
import FavoriteBtn from './FavoriteBtn.vue'
import StatusBadge from './StatusBadge.vue'

defineProps<{
  site: Site
}>()
</script>

<template>
  <div class="flex items-center justify-between gap-2 mb-2">
    <Text variant="h1" as="h2">
      {{ site.name }}
    </Text>
    <FavoriteBtn :site />
  </div>
  <div class="flex items-center gap-2 flex-wrap-reverse">
    <StatusBadge :status="site.conservation_status" />
    <Text variant="muted" class="inline">
      {{ site.city }}, {{ site.province }}
    </Text>
  </div>
</template>
