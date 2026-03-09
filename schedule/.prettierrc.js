/**
 * Prettier Configuration for Django
 */
module.exports = {
  // デフォルト設定
  semi: true,
  singleQuote: false,
  quoteProps: "as-needed",
  jsxSingleQuote: false,
  trailingComma: "es5",
  bracketSpacing: true,
  arrowParens: "always",
  rangeStart: 0,
  rangeEnd: Infinity,
  jsxBracketSameLine: false,
  requirePragma: false,
  insertPragma: false,
  proseWrap: "preserve",
  htmlWhitespaceSensitivity: "ignore", // ← Djangoテンプレートでは ignore にするのが安全
  vueIndentScriptAndStyle: false,
  // endOfLine: "lf",
  embeddedLanguageFormatting: "auto",

  // Django プラグイン追加
  plugins: ["prettier-plugin-django"], 
};
