import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { join, relative } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme } from 'vitepress'

const DOCS = fileURLToPath(new URL('..', import.meta.url))

// 侧边栏按领域分组；新增领域时在这里补一项
const DOMAINS = ['computing', 'math', 'ai']

// 这些目录只是条目类型或 Lab 的容器，侧边栏里不单列一层（labs 例外，单独成组）
const TYPE_DIRS = new Set(['books', 'papers', 'courses'])
const SKIP_DIRS = new Set(['images'])

/** 取 Markdown 文件的 H1 作为标题，没有 H1 时退回文件名 */
function titleOf(file: string): string {
  const h1 = readFileSync(file, 'utf8').match(/^# (.+)$/m)
  return h1 ? h1[1].trim() : file.split('/').pop()!.replace(/\.md$/, '')
}

/** 站内链接：README.md 对应目录本身（见 rewrites），其余去掉 .md */
function linkOf(file: string): string {
  const rel = relative(DOCS, file).replace(/\.md$/, '')
  return '/' + rel.replace(/(^|\/)README$/, '$1')
}

/** 把一个目录下的条目展开成侧边栏项 */
function itemsOf(dir: string): DefaultTheme.SidebarItem[] {
  const items: DefaultTheme.SidebarItem[] = []
  for (const name of readdirSync(dir).sort()) {
    const path = join(dir, name)
    if (statSync(path).isDirectory()) {
      if (SKIP_DIRS.has(name)) continue
      if (TYPE_DIRS.has(name)) {
        items.push(...itemsOf(path))
        continue
      }
      const readme = join(path, 'README.md')
      items.push({
        text: existsSync(readme) ? titleOf(readme) : name === 'labs' ? 'Lab 总结' : name,
        link: existsSync(readme) ? linkOf(readme) : undefined,
        collapsed: true,
        items: itemsOf(path),
      })
    } else if (name.endsWith('.md') && name !== 'README.md') {
      items.push({ text: titleOf(path), link: linkOf(path) })
    }
  }
  return items
}

/** 每个领域一份侧边栏，主题 README 的 H1 作为分组名 */
function sidebar(): DefaultTheme.SidebarMulti {
  const result: DefaultTheme.SidebarMulti = {}
  for (const domain of DOMAINS) {
    const domainDir = join(DOCS, domain)
    if (!existsSync(domainDir)) continue
    result[`/${domain}/`] = readdirSync(domainDir)
      .sort()
      .map((topic) => join(domainDir, topic))
      .filter((dir) => statSync(dir).isDirectory())
      .map((dir) => ({
        text: titleOf(join(dir, 'README.md')),
        link: linkOf(join(dir, 'README.md')),
        items: itemsOf(dir),
      }))
  }
  return result
}

export default defineConfig({
  lang: 'zh-CN',
  title: 'CS 与数学笔记',
  description: '计算机系统、数学与 AI 的自学路线和笔记',
  base: '/Tiga-CS-Math-Notes/',
  cleanUrls: true,

  // 目录型条目在 GitHub 上用 README.md 作入口，站点上把它映射成目录首页
  rewrites: (id) => id.replace(/(^|\/)README\.md$/, '$1index.md'),

  markdown: {
    math: true,
    // 标题锚点按 GitHub 的规则生成，同一个 #锚点 在 GitHub 和站点上都能跳转
    anchor: {
      slugify: (s) =>
        s.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N}\p{Pc}\- ]/gu, '').replace(/ /g, '-'),
    },
    config(md) {
      // 源文件里指向 README.md 的链接同步改成 index.md，与 rewrites 对应
      md.core.ruler.push('readme-links', (state) => {
        for (const token of state.tokens) {
          for (const child of token.children ?? []) {
            const href = child.type === 'link_open' ? child.attrGet('href') : null
            if (href && !/^[a-z]+:/i.test(href)) {
              child.attrSet('href', href.replace(/(^|\/)README\.md(?=#|$)/, '$1index.md'))
            }
          }
        }
      })
    },
  },

  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      { text: '学习路线', link: '/roadmap' },
    ],
    sidebar: sidebar(),
    socialLinks: [{ icon: 'github', link: 'https://github.com/Tiga801/Tiga-CS-Math-Notes' }],
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    darkModeSwitchLabel: '外观',
    lightModeSwitchTitle: '切换到浅色模式',
    darkModeSwitchTitle: '切换到深色模式',
    sidebarMenuLabel: '目录',
    returnToTopLabel: '回到顶部',
    footer: {
      message: '笔记采用 CC BY-NC-SA 4.0 许可，站点代码采用 MIT 许可',
    },
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索', buttonAriaLabel: '搜索' },
          modal: {
            noResultsText: '没有找到结果',
            resetButtonTitle: '清除查询',
            displayDetails: '显示详细列表',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' },
          },
        },
        miniSearch: {
          options: {
            // 默认分词按空格切，中文整句成一个词；改用 Intl.Segmenter 按词切。
            // 这个函数会被序列化到浏览器端执行，不能引用外部变量。
            tokenize: (text: string) =>
              [...new Intl.Segmenter('zh-CN', { granularity: 'word' }).segment(text)]
                .filter((s) => s.isWordLike)
                .map((s) => s.segment),
          },
        },
      },
    },
  },
})
