<!-- eslint-disable vue/multi-word-component-names -->
<script setup lang="ts">
import { cn } from '@/lib/utils'
import type { Component, HTMLAttributes } from 'vue'
import { defineProps, withDefaults } from 'vue'

type TextVariants =
  | 'h1'
  | 'h2'
  | 'h3'
  | 'h4'
  | 'p'
  | 'sm'
  | 'muted'
  | 'muted-sm'
  | 'destructive'
  | 'destructive-sm'

const props = withDefaults(
  defineProps<{
    variant?: TextVariants
    as?: keyof HTMLElementTagNameMap | Component
    class?: string
  }>(),
  {
    size: 'md',
    variant: 'p',
  },
)

const variants: Record<TextVariants, HTMLAttributes['class']> = {
  h1: 'text-4xl font-semibold tracking-tight',
  h2: 'text-3xl font-semibold tracking-tight',
  h3: 'text-2xl font-semibold tracking-tight',
  h4: 'text-xl  font-semibold tracking-tight',
  p: '',
  sm: 'text-sm leading-none',
  muted: 'text-muted-foreground',
  'muted-sm': 'text-sm leading-none text-muted-foreground',
  destructive: 'text-destructive-foreground',
  'destructive-sm': 'text-sm leading-none text-destructive-foreground',
}

const defaultTagByVariant: Record<TextVariants, string> = {
  h1: 'h1',
  h2: 'h2',
  h3: 'h3',
  h4: 'h4',
  p: 'p',
  sm: 'span',
  muted: 'p',
  'muted-sm': 'span',
  destructive: 'p',
  'destructive-sm': 'span',
}
</script>

<template>
  <component
    :is="props.as || defaultTagByVariant[props.variant]"
    :class="cn(variants[props.variant], props.class)"
    v-bind="$attrs"
  >
    <slot />
  </component>
</template>
