<script setup lang="ts">
import type { Tag } from '@/api/_generated'

import { useRouter } from 'vue-router'

import Text from '../Text.vue'

defineProps<{
  tags?: Tag[]
}>()

const router = useRouter()

const navigateToTag = (tagId: number) => {
  router.push({
    name: 'sites.index',
    query: { tags: tagId.toString() },
  })
}
</script>

<template>
  <section v-if="tags && tags.length > 0" class="mb-8">
    <Text variant="h2" as="h3" class="mb-3">Tags ({{ tags.length }})</Text>
    <div class="flex flex-wrap gap-2">
      <button
        v-for="tag in tags"
        :key="tag.name"
        @click="tag.id !== undefined && navigateToTag(tag.id)"
        class="inline-flex px-1.5 py-0.5 rounded-sm text-xs bg-primary/10 text-primary hover:bg-primary/20 transition-colors border border-primary/20 cursor-pointer"
        :aria-label="`Filtrar por tag ${tag.name}`"
      >
        {{ tag.name }}
      </button>
    </div>
  </section>
</template>
