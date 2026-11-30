import cv2,numpy as np
im=cv2.imread('n/f_raw.jpg')
h,w=im.shape[:2]
x0,x1,y0,y1=1780,2160,1090,1620
roi=im[y0:y1,x0:x1].astype(np.int32)
b,g,r=roi[...,0],roi[...,1],roi[...,2]
blue=(b>r+35)&(b>90)
dark=(r<70)&(g<70)&(b<70)
m=np.zeros((h,w),np.uint8)
sub=np.zeros(roi.shape[:2],np.uint8)
sub[blue]=255
# donkere strepen alleen op de schoen (rechterdeel, boven de noppen)
d2=np.zeros_like(sub); d2[dark]=255; d2[:, :170]=0; d2[430:,:]=0; d2[:150,:]=0
sub=cv2.bitwise_or(sub,d2)
sub=cv2.dilate(sub,np.ones((13,13),np.uint8))
m[y0:y1,x0:x1]=sub
out=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
cv2.imwrite('n/f_raw.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,93])
cv2.imwrite('n/f_dbg.jpg',np.hstack([im[y0-100:y1+100,x0-300:x1],out[y0-100:y1+100,x0-300:x1]]))
