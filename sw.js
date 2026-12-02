/* sw.js — 답장 알림만 담당 (오프라인 캐시는 안 함: 사이트를 고치면 바로 반영되게) */
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });

self.addEventListener('push', function (e) {
    var d = {};
    try { d = e.data ? e.data.json() : {}; } catch (err) { d = { body: e.data ? e.data.text() : '' }; }
    // 알림 그림: 사이트가 캐시에 넣어 둔 캐릭터 프사 (없으면 앱 아이콘). 아이폰은 이 값과 상관없이 홈 화면 아이콘을 씀
    var icon = caches.open('talk').then(function (c) { return c.match('notif-icon'); })
        .then(function (r) { return r ? r.text() : ''; }).catch(function () { return ''; });
    var jobs = [icon.then(function (ic) { return self.registration.showNotification(d.title || '톡', {
        body: d.body || '새 메시지가 왔어요',
        icon: ic || 'theme/icon-192.png',
        badge: 'theme/icon-192.png',
        tag: d.tag || 'chat',
        renotify: true,
        data: { url: d.url || './' }
    }); })];
    if (self.navigator && self.navigator.setAppBadge) jobs.push(self.navigator.setAppBadge(d.badge || 1).catch(function () {}));
    e.waitUntil(Promise.all(jobs));
});

self.addEventListener('notificationclick', function (e) {
    e.notification.close();
    var url = new URL((e.notification.data && e.notification.data.url) || './', self.registration.scope).href;
    e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(function (list) {
        for (var i = 0; i < list.length; i++) { if ('focus' in list[i]) return list[i].focus(); }
        return self.clients.openWindow ? self.clients.openWindow(url) : null;
    }));
});
