# Silueta: máscara de GrabCut con los huecos interiores rellenos (agujeros y corazón se recortan en seg4.py).
# A diferencia de Bellator, aquí el marco no es blanco y la máscara cruda ya sigue bien la garganta cóncava.
import cv2, numpy as np
im=cv2.imread('src/1.png'); m=cv2.imread('assets/mask_raw.png',0)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m)
keep=np.zeros_like(m)
for i in range(1,n):
    if st[i,4]>200: keep[lab==i]=255
ff=keep.copy(); h,w=ff.shape; cv2.floodFill(ff,np.zeros((h+2,w+2),np.uint8),(0,0),255)
sil=keep|cv2.bitwise_not(ff)
cv2.imwrite('assets/sil.png',sil)
v=im.copy(); v[sil==0]=(v[sil==0]*0.3+np.array([200,0,200])*0.7).astype(np.uint8)
cv2.imwrite('/tmp/claude-0/-home-user-PADEL-LOBB/05bc97dc-cb01-5db7-971f-ff3d5fd7f4f4/scratchpad/segv.png',v[260:980,190:620])
