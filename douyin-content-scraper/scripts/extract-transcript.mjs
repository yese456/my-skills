/**
 * 抖音视频文案提取辅助脚本
 *
 * 用法（通过 CDP eval 调用）：
 *   node extract-transcript.mjs --target <targetId> --proxy http://localhost:3456
 *
 * 或直接在 CDP /eval 中粘贴 extractFromPage() 函数体执行
 */

// ============================================================
// 页内提取函数 —— 直接通过 CDP /eval 执行
// ============================================================

/**
 * 从抖音搜索结果页提取视频卡片信息
 * 在搜索结果页的浏览器控制台中执行
 */
function extractSearchResults(maxCount = 10) {
  const results = [];

  // 探测卡片容器：按优先级尝试多种选择器
  let cards = document.querySelectorAll('[data-e2e="search-card-container"]');
  if (cards.length === 0) {
    cards = document.querySelectorAll('[data-e2e="scroll-list"] > div');
  }
  if (cards.length === 0) {
    // 降级：查找所有包含视频链接的容器
    const videoLinks = document.querySelectorAll('a[href*="/video/"]');
    const seen = new Set();
    videoLinks.forEach(link => {
      let parent = link.parentElement;
      for (let i = 0; i < 5 && parent; i++) {
        if (parent.querySelector('a[href*="/video/"]') && !seen.has(parent)) {
          seen.add(parent);
          cards = Array.from(seen).map(el => el);
          break;
        }
        parent = parent.parentElement;
      }
    });
  }

  cards.forEach((card, index) => {
    if (index >= maxCount) return;

    // 提取标题
    const titleEl = card.querySelector('[data-e2e="search-card-title"]')
      || card.querySelector('.EQaHT')
      || card.querySelector('p.title')
      || card.querySelector('a[href*="/video/"] span');
    const title = titleEl ? titleEl.textContent.trim() : '';

    // 提取作者
    const authorEl = card.querySelector('[data-e2e="search-card-nickname"]')
      || card.querySelector('.FwfVA')
      || card.querySelector('[data-e2e="search-card-author"]');
    const author = authorEl ? authorEl.textContent.trim() : '';

    // 提取视频链接
    const linkEl = card.querySelector('a[href*="/video/"]') || card.querySelector('a[href*="/note/"]');
    const videoLink = linkEl ? linkEl.href : '';

    // 提取作者主页链接
    const authorLinkEl = card.querySelector('a[href*="/user/"]');
    const authorLink = authorLinkEl ? authorLinkEl.href : '';

    // 提取播放量
    const playEl = card.querySelector('[data-e2e="search-card-play"]')
      || card.querySelector('.vBACm')
      || card.querySelector('.play-count');
    const playText = playEl ? playEl.textContent.trim() : '0';
    const playCount = parseCount(playText);

    // 提取点赞数
    const likeEl = card.querySelector('[data-e2e="search-card-like"]')
      || card.querySelector('.like-count');
    const likeText = likeEl ? likeEl.textContent.trim() : '0';
    const likeCount = parseCount(likeText);

    // 提取描述
    const descEl = card.querySelector('[data-e2e="search-card-desc"]')
      || card.querySelector('.video-info-detail');
    const desc = descEl ? descEl.textContent.trim() : '';

    // 提取封面
    const imgEl = card.querySelector('img');
    const cover = imgEl ? imgEl.src : '';

    if (videoLink) {
      results.push({
        title,
        author,
        authorLink,
        videoLink,
        playCount,
        likeCount,
        desc,
        cover
      });
    }
  });

  return results;
}

/**
 * 从视频详情页提取完整文案
 * 在视频详情页的浏览器控制台中执行
 */
function extractVideoTranscript() {
  const result = {
    title: '',
    author: '',
    desc: '',
    tags: [],
    videoUrl: '',
    transcript: '',
    hasSubtitle: false,
    subtitleUrl: ''
  };

  // 提取标题
  const titleEl = document.querySelector('[data-e2e="video-title"]')
    || document.querySelector('h1')
    || document.querySelector('.video-info-detail h1');
  result.title = titleEl ? titleEl.textContent.trim() : '';

  // 提取作者
  const authorEl = document.querySelector('[data-e2e="video-author-nickname"]')
    || document.querySelector('[data-e2e="video-author-name"]');
  result.author = authorEl ? authorEl.textContent.trim() : '';

  // 提取视频描述/文案（核心字段）
  const descEl = document.querySelector('[data-e2e="video-desc"]')
    || document.querySelector('.video-info-detail .desc')
    || document.querySelector('.video-info-detail');
  if (descEl) {
    result.desc = descEl.textContent.trim();
  }

  // 提取话题标签
  const tagEls = document.querySelectorAll('[data-e2e="video-tag"] a, .hashtag a, a[href*="/hashtag/"]');
  result.tags = Array.from(tagEls).map(el => el.textContent.trim()).filter(Boolean);

  // 提取视频源URL
  const videoEl = document.querySelector('video');
  if (videoEl) {
    result.videoUrl = videoEl.src || videoEl.querySelector('source')?.src || '';

    // 检查字幕
    const trackEls = videoEl.querySelectorAll('track');
    if (trackEls.length > 0) {
      result.hasSubtitle = true;
      result.subtitleUrl = trackEls[0].src || '';
    }
  }

  // 查找页面内嵌的字幕数据
  // 抖音有时将字幕数据放在 window 对象或 script 标签中
  const scriptTags = document.querySelectorAll('script');
  for (const script of scriptTags) {
    const content = script.textContent || '';
    if (content.includes('subtitle') && content.includes('url')) {
      try {
        const match = content.match(/"subtitle"_:\s*{[^}]*"url"_:\s*"([^"]+)"/);
        if (match) {
          result.hasSubtitle = true;
          result.subtitleUrl = match[1].replace(/\\u002F/g, '/');
          break;
        }
      } catch (e) {
        // 忽略解析错误
      }
    }
  }

  // 检查 performance entries 中的字幕请求
  if (!result.hasSubtitle) {
    const entries = performance.getEntriesByType('resource');
    const subtitleEntry = entries.find(e =>
      e.name.includes('subtitle') || e.name.includes('caption') || e.name.includes('srt')
    );
    if (subtitleEntry) {
      result.hasSubtitle = true;
      result.subtitleUrl = subtitleEntry.name;
    }
  }

  result.transcript = result.desc;
  return result;
}

/**
 * 解析抖音的数字格式
 * "1.2万" -> 12000
 * "3.5亿" -> 350000000
 * "1234" -> 1234
 */
function parseCount(text) {
  if (!text || typeof text !== 'string') return 0;
  text = text.trim().replace(/[^0-9.万亿kKmM]/g, '');
  if (!text) return 0;

  if (text.includes('亿')) {
    return Math.round(parseFloat(text) * 100000000);
  }
  if (text.includes('万')) {
    return Math.round(parseFloat(text) * 10000);
  }
  if (text.includes('k') || text.includes('K')) {
    return Math.round(parseFloat(text) * 1000);
  }
  if (text.includes('m') || text.includes('M')) {
    return Math.round(parseFloat(text) * 1000000);
  }
  return parseInt(text, 10) || 0;
}

// 导出供 Node.js 环境使用
export { extractSearchResults, extractVideoTranscript, parseCount };
