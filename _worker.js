/* Cloudflare Pages worker: canonical host, cache-friendly defaults.
 * www.beanalogue.com → 301 to the apex; everything else is static. */
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === 'www.beanalogue.com') {
      url.hostname = 'beanalogue.com';
      return Response.redirect(url.toString(), 301);
    }
    const res = await env.ASSETS.fetch(request);
    if (res.status === 404) {
      const fb = await env.ASSETS.fetch(new Request(new URL('/404.html', url), request));
      if (fb.ok) return new Response(fb.body, { status: 404, headers: fb.headers });
    }
    return res;
  }
};
