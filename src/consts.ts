// 文件说明：存放全站全局常量数据（网站标题与描述等）。
// 原代码注释：模板默认站点标题
// export const SITE_TITLE = 'Astro Blog';
// 原代码注释：模板默认站点描述
// export const SITE_DESCRIPTION = 'Welcome to my website!';

export const SITE_TITLE = 'Eccentric Event';
// 原代码注释：export const SITE_DESCRIPTION = 'A collection of eccentric interactions and gestures.';
export const SITE_DESCRIPTION = 'Hand-gesture particle effects — six live visual modes to explore.';

/** 是否在导航与首页展示手势、钢铁侠入口（暂时关闭时可改回 true） */
export const NAV_SHOW_GESTURE_IRONMAN = false;

/** ICP 备案号（大陆服务器站点需在页脚展示并链接到工信部） */
export const ICP_LICENSE = '苏ICP备2026097860号';
export const ICP_LICENSE_URL = 'https://beian.miit.gov.cn/';

/**
 * 公安备案号（公网安备）。留空则不渲染。
 * 申请地址：https://beian.mps.gov.cn （全国互联网安全管理服务平台）
 * 拿到编号后填成形如：'苏公网安备32010502001234号'
 */
export const PSB_LICENSE = '';
export const PSB_LICENSE_URL = 'https://beian.mps.gov.cn/';