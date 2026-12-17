import sys
s=open('src/src.html').read()
peer=open('/tmp/dl/peerjs-1.5.4/package/dist/peerjs.min.js').read().replace('</script','<\\/script')
qr=open('/tmp/dl/qrcode-generator-1.4.4/package/qrcode.js').read().replace('</script','<\\/script')
s=s.replace('/*PEERJS*/',peer.replace('//# sourceMappingURL=peerjs.min.js.map','')).replace('/*QRCODE*/',qr)
open('index.html','w').write(s)
