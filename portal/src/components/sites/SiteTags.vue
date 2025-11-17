<script setup lang="ts">
import type { Tag } from '@/api/_generated'
import { useRouter } from 'vue-router'

defineProps<{
  tags?: Tag[]
}>()

const router = useRouter()

const navigateToTag = (tag: string) => {
  router.push({
    name: 'sites.index',
    query: { tag },
  })
}
</script>

<template>
  <section v-if="tags && tags.length > 0" class="mb-8">
    <h2 class="text-xl font-semibold text-foreground mb-3">Tags ({{ tags.length }})</h2>
    <div class="flex flex-wrap gap-2">
      <button
        v-for="tag in tags"
        :key="tag.name"
        @click="navigateToTag(tag.name)"
        class="inline-flex items-center px-3 py-1 rounded-md text-sm font-medium bg-primary/10 text-primary hover:bg-primary/20 transition-colors border border-primary/20 cursor-pointer"
        :aria-label="`Filtrar por tag ${tag.name}`"
      >
        {{ tag.name }}
      </button>
    </div>
  </section>
</template>
