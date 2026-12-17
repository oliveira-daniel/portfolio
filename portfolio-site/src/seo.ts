import type { RouteLocationNormalizedLoaded } from 'vue-router'
import type { VueHeadClient } from '@unhead/vue'

export const SITE_URL = 'https://oliveira-daniel.github.io/portfolio'

const seoByRoute: Record<
  string,
  { title: string; description: string; path: string }
> = {
  home: {
    title: 'Daniel Oliveira | Desenvolvedor e pesquisador em IA aplicada',
    description:
      'Agentes inteligentes, RAG, automação e engenharia de software para empresas, instituições e projetos de P&D.',
    path: '/',
  },
  servicos: {
    title: 'Serviços em IA, automação e P&D | Daniel Oliveira',
    description:
      'Consultoria e desenvolvimento em IA aplicada, agentes, RAG, automação, otimização e produtos digitais.',
    path: '/servicos',
  },
  projetos: {
    title: 'Portfólio de IA, agentes e automação | Daniel Oliveira',
    description:
      'Projetos em inteligência artificial, RAG, sistemas multiagentes, prospecção, licitações e produtos educacionais.',
    path: '/projetos',
  },
  academico: {
    title: 'Produção acadêmica e pesquisa | Daniel Oliveira',
    description:
      'Publicações, orientações, grupos de pesquisa e formação acadêmica de Daniel de Oliveira.',
    path: '/academico',
  },
  trajetoria: {
    title: 'Trajetória profissional e acadêmica | Daniel Oliveira',
    description:
      'Carreira em tecnologia, IA aplicada, engenharia de software, docência, coordenação e pesquisa desde 1998.',
    path: '/trajetoria',
  },
  blog: {
    title: 'Artigos e insights sobre IA | Daniel Oliveira',
    description:
      'Publicações sobre IA aplicada, agentes, RAG, automação, engenharia de software e educação.',
    path: '/blog',
  },
}

const fallback = seoByRoute.home

export function applySeo(head: VueHeadClient<any>, route: RouteLocationNormalizedLoaded) {
  const seo = seoByRoute[route.name?.toString() ?? ''] ?? fallback
  const url = `${SITE_URL}${seo.path}`
  const image = `${SITE_URL}/og-cover.png`

  head.push({
    title: seo.title,
    meta: [
      { name: 'description', content: seo.description },
      { property: 'og:title', content: seo.title },
      { property: 'og:description', content: seo.description },
      { property: 'og:type', content: 'website' },
      { property: 'og:locale', content: 'pt_BR' },
      { property: 'og:url', content: url },
      { property: 'og:image', content: image },
      { property: 'og:image:width', content: '1200' },
      { property: 'og:image:height', content: '630' },
      {
        property: 'og:image:alt',
        content: 'Daniel de Oliveira - IA aplicada, agentes, RAG e engenharia de software',
      },
      { name: 'twitter:card', content: 'summary_large_image' },
      { name: 'twitter:title', content: seo.title },
      { name: 'twitter:description', content: seo.description },
      { name: 'twitter:image', content: image },
    ],
    link: [{ rel: 'canonical', href: url }],
  })
}
