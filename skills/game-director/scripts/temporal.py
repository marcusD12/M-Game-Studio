def sequence(d,path):
    from PIL import Image,ImageChops,ImageStat
    files=d['frames']
    if not isinstance(files,list) or len(files)<3:raise ValueError('supply at least three ordered frames')
    paths=[path(f) for f in files]
    if len(set(paths))!=len(paths):raise ValueError('repeated input path')
    previous=None;changes=[];means=[];dark=[];bright=[]
    for p in paths:
        with Image.open(p) as src:
            if previous is None:
                size=src.size
                x,y,X,Y=d.get('region',[0,0,*size])
                if any(type(v)!=int for v in (x,y,X,Y)) or not 0<=x<X<=size[0] or not 0<=y<Y<=size[1]:raise ValueError('invalid crop')
            if src.size!=size:raise ValueError('resolution changed')
            if src.mode not in ['RGB','RGBA','L']:raise ValueError('8-bit SDR inputs only')
            im=src.crop((x,y,X,Y)).convert('L')
        hist=im.histogram();count=(X-x)*(Y-y)
        means.append(ImageStat.Stat(im).mean[0]);dark.append(sum(hist[:3])/count);bright.append(sum(hist[-3:])/count)
        if previous is not None:changes.append(ImageStat.Stat(ImageChops.difference(im,previous)).mean[0])
        previous=im
    peak=max(changes);i=changes.index(peak)
    return dict(peak_delta=peak,mean_delta=sum(changes)/len(changes),peak_pair=files[i:i+2],max_dark_fraction=max(dark),max_bright_fraction=max(bright),brightness_span=max(means)-min(means),frames=len(files),scope='SDR luma proxy. Inspect motion, exposure and intentional lighting changes manually.')
