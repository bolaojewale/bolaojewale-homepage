import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";
import UnoCSS from "@unocss/astro";
import icon from "astro-icon";

// https://astro.build/config
export default defineConfig({
  site: "https://bolaojewale.com/",
  // Astro 7 defaults to JSX-style whitespace stripping, which removes the
  // spaces between inline elements that the templates rely on
  compressHTML: true,
  // robots.txt is a static file in public/
  integrations: [
    sitemap(),
    UnoCSS({ injectReset: true }),
    icon(),
  ],
});
