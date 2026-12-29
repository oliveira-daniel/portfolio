import type { RouteLocationNormalizedLoaded } from 'vue-router'
import type { VueHeadClient } from '@unhead/vue'
import seoConfig from './data/seo-routes.json'

export const SITE_URL = seoConfig.siteUrl

type RouteSeo = { title: string; description: string; path: string }

const seoByRoute = seoConfig.routes as Record<string, RouteSeo>
const fallback = seoByRoute.home

export function applySeo(head: VueHeadClient<any>, route: RouteLocationNormalizedLoaded) {
  const seo = seoByRoute[route.name?.toString() ?? ''] ?? fallback
  const url = `${SITE_URL}${seo.path}`
  const image = seoConfig.image

  head.push({
    title: seo.title,
    meta: [
      { name: 'description', content: seo.description },
      { name: 'robots', content: 'index,follow' },
      { property: 'og:title', content: seo.title },
      { property: 'og:description', content: seo.description },
      { property: 'og:type', content: 'website' },
      { property: 'og:locale', content: 'pt_BR' },
      { property: 'og:url', content: url },
      { property: 'og:image', content: image },
      { property: 'og:image:width', content: '1200' },
      { property: 'og:image:height', content: '630' },
      { property: 'og:image:alt', content: seoConfig.imageAlt },
      { name: 'twitter:card', content: 'summary_large_image' },
      { name: 'twitter:title', content: seo.title },
      { name: 'twitter:description', content: seo.description },
      { name: 'twitter:image', content: image },
    ],
    link: [{ rel: 'canonical', href: url }],
  })
}
