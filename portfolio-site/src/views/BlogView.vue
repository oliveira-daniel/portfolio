<script setup lang="ts">
import { ArrowUpRight } from '@lucide/vue'
import GlassCard from '../components/GlassCard.vue'

const artigos = [
  {
    titulo: 'Por que não deixei a IA calcular orçamentos: lições de arquitetura para um sistema multiagentes',
    data: '3 dez. 2026',
    leitura: '5 min',
    resumo: 'Como separar LLMs de motores determinísticos em triagem de editais, briefing multimodal, acervo técnico e orçamento auditável com Python, FastAPI e PostgreSQL.',
    tags: ['Multiagentes', 'LLMs', 'FastAPI'],
    url: 'https://www.linkedin.com/pulse/por-que-n%C3%A3o-deixei-ia-calcular-or%C3%A7amentos-li%C3%A7%C3%B5es-de-para-de-oliveira-9jpdf/',
  },
  {
    titulo: 'Do chatbot ao agente que opera sistemas: multiagentes no OpenProject',
    data: '8 dez. 2026',
    leitura: '5 min',
    resumo: 'Arquitetura do Plux com três agentes de permissões delimitadas, tool calling, credenciais separadas de leitura e escrita e stack Python, FastAPI e Agno.',
    tags: ['Agentes', 'Agno', 'OpenProject'],
    url: 'https://www.linkedin.com/pulse/do-chatbot-que-d%C3%A1-dicas-ao-agente-opera-sistemas-para-de-oliveira-igibe/',
  },
  {
    titulo: 'Quando usar SQL, Contexto Direto ou RAG em produção',
    data: '11 dez. 2026',
    leitura: '6 min',
    resumo: 'Trade-offs entre SQL exato, Contexto Direto com modelos multimodais e RAG com Qdrant, embeddings locais, query rewriting e fontes rastreáveis.',
    tags: ['RAG', 'SQL', 'Qdrant'],
    url: 'https://www.linkedin.com/pulse/nem-todo-problema-de-contexto-se-resolve-com-rag-usar-de-oliveira-yteof/',
  },
  {
    titulo: 'Além do chatbot: sistemas multiagentes na capacitação corporativa',
    data: '15 dez. 2026',
    leitura: '5 min',
    resumo: 'Microlearning adaptativo com curadoria humana, aplicação no Hub de Capacitação e a base do MAGMA Framework, pesquisado no pós-doutorado.',
    tags: ['Multiagentes', 'Microlearning', 'MAGMA'],
    url: 'https://www.linkedin.com/pulse/al%C3%A9m-do-chatbot-como-sistemas-multiagentes-est%C3%A3o-daniel-de-oliveira-pwszf/',
  },
]
</script>

<template>
  <h1 class="text-3xl font-bold text-brand-dark mb-2">Artigos técnicos</h1>
  <p class="text-brand-dark/60 mb-8">
    Decisões reais de arquitetura, trade-offs e sistemas de IA aplicada em problemas de negócio.
  </p>

  <div class="grid md:grid-cols-2 gap-4">
    <GlassCard v-for="artigo in artigos" :key="artigo.url" class="flex flex-col">
      <p class="text-xs text-brand-dark/60 mb-2">{{ artigo.data }} · {{ artigo.leitura }} de leitura</p>
      <h2 class="text-lg font-semibold text-brand-dark leading-snug">{{ artigo.titulo }}</h2>
      <p class="text-sm text-brand-dark/70 mt-3">{{ artigo.resumo }}</p>
      <div class="flex flex-wrap gap-1.5 mt-4">
        <span v-for="tag in artigo.tags" :key="tag" class="badge badge-green">{{ tag }}</span>
      </div>
      <a
        :href="artigo.url"
        target="_blank"
        rel="noopener"
        class="inline-flex items-center gap-1 text-sm font-semibold text-brand-green hover:underline mt-auto pt-5"
      >
        Ler artigo no LinkedIn <ArrowUpRight class="w-3.5 h-3.5" />
      </a>
    </GlassCard>
  </div>
</template>
