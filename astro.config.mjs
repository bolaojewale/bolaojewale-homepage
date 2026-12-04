import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";
import robotsTxt from "astro-robots-txt";
import UnoCSS from "@unocss/astro";
import icon from "astro-icon";

// https://astro.build/config
export default defineConfig({
  site: "https://bolaojewale.com/",
  // Astro 7 defaults to JSX-style whitespace stripping, which removes the
  // spaces between inline elements that the templates rely on
  compressHTML: true,
  integrations: [
    sitemap(),
    robotsTxt({
      sitemap: [
        "https://bolaojewale.com/sitemap-index.xml",
        "https://bolaojewale.com/sitemap-0.xml",
      ],
    }),
    UnoCSS({ injectReset: true }),
    icon(),
  ],
});
