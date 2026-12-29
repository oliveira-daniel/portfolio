import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const distDir = path.join(root, 'dist')
const seoConfig = JSON.parse(
  readFileSync(path.join(root, 'src/data/seo-routes.json'), 'utf-8'),
)
const template = readFileSync(path.join(distDir, 'index.html'), 'utf-8')

function escapeHtml(value) {
  return value
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
}

function escapeRegExp(value) {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

function replaceTag(html, regex, replacement, label) {
  if (regex.test(html)) return html.replace(regex, replacement)
  return html.replace('</head>', `    ${replacement}\n  </head>`)
}

function metaTag(html, attr, key, content) {
  const safeKey = escapeRegExp(key)
  const tag = `<meta ${attr}="${key}" content="${escapeHtml(content)}" />`
  return replaceTag(html, new RegExp(`<meta\\s+[^>]*${attr}="${safeKey}"[^>]*>`, 'g'), tag, key)
}

for (const [key, route] of Object.entries(seoConfig.routes)) {
  const url = `${seoConfig.siteUrl}${route.path}`
  let html = template

  html = replaceTag(
    html,
    /<title>[\s\S]*?<\/title>/,
    `<title>${escapeHtml(route.title)}</title>`,
    'title',
  )
  html = metaTag(html, 'name', 'description', route.description)
  html = metaTag(html, 'name', 'robots', 'index,follow')
  html = replaceTag(
    html,
    /<link\s+rel="canonical"[^>]*>/g,
    `<link rel="canonical" href="${url}" />`,
    'canonical',
  )
  html = metaTag(html, 'property', 'og:title', route.title)
  html = metaTag(html, 'property', 'og:description', route.description)
  html = metaTag(html, 'property', 'og:url', url)
  html = metaTag(html, 'property', 'og:image', seoConfig.image)
  html = metaTag(html, 'property', 'og:image:alt', seoConfig.imageAlt)
  html = metaTag(html, 'name', 'twitter:title', route.title)
  html = metaTag(html, 'name', 'twitter:description', route.description)
  html = metaTag(html, 'name', 'twitter:image', seoConfig.image)

  if (key === 'home') {
    writeFileSync(path.join(distDir, 'index.html'), html)
  } else {
    const slug = route.path.replace(/^\/+|\/+$/g, '')
    const outDir = path.join(distDir, slug)
    mkdirSync(outDir, { recursive: true })
    writeFileSync(path.join(outDir, 'index.html'), html)
  }
  console.log(`Prerendered metadata: ${url}`)
}
