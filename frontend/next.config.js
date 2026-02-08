// frontend/next.config.js
/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,

  // IMPORTANT: force Next.js to treat THIS folder as root
  turbopack: {
    root: __dirname,
  },
}

module.exports = nextConfig
