export default [{
  files: ["**/*.js"],
  languageOptions: { ecmaVersion: 2023, sourceType: "script",
    globals: Object.fromEntries(["window","document","console","location","navigator","localStorage","sessionStorage","setTimeout","setInterval","clearTimeout","clearInterval","MutationObserver","Notification","Blob","URL","FileReader","getComputedStyle","innerWidth","innerHeight","Node","CSS","history","AudioContext","confirm","prompt","alert","requestAnimationFrame","performance","Promise","JSON","Math","Date","Object","Array","String","Number","RegExp","Set","Map","Symbol","Error","isNaN","parseInt","parseFloat","encodeURIComponent","Intl",
      "GM_getValue","GM_setValue","GM_registerMenuCommand","GM_xmlhttpRequest","GM_setClipboard","GM_info","unsafeWindow","$","stage","Game","requirejs","images","lib","CustomEvent","structuredClone","TextEncoder","crypto","btoa","atob","Image","HTMLElement","ResizeObserver","matchMedia","screen","DOMParser","queueMicrotask","AbortController","WeakMap","Intl","CSS","Event","GM_info"].map(g=>[g,"readonly"])) },
  rules: { "no-undef":"error", "no-dupe-keys":"error", "no-unreachable":"error", "no-const-assign":"error", "no-redeclare":"error", "no-self-assign":"warn", "no-dupe-else-if":"error", "no-unused-vars":["warn",{args:"none", caughtErrors:"none"}], "no-use-before-define":"off", "no-cond-assign":"off", "no-empty":"off" }
}]
