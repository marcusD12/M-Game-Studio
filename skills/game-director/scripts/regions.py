"""Find blank or sparsely structured areas in reviewed SDR crops."""
def regions(d,path):
    from PIL import Image,ImageFilter,ImageChops
    records=d['samples']
    if not isinstance(records,list) or not records:raise ValueError('supply sampled regions')
    rows=[];seen=set()
    for rec in records:
        name=rec['name'];frame=rec['frame']
        if not isinstance(name,str) or not name.strip() or type(frame)!=int or (name,frame) in seen:raise ValueError('unique region and frame required')
        seen.add((name,frame))
        x,y,X,Y=rec['box']
        with Image.open(path(rec['file'])) as im:
            if im.mode not in ['RGB','RGBA','L'] or any(type(i)!=int for i in [x,y,X,Y]) or not 0<=x<X<=im.width or not 0<=y<Y<=im.height or min(X-x,Y-y)<32:raise ValueError('need a valid 32px or larger SDR crop')
            gray=im.crop((x,y,X,Y)).convert('L').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(1))
        w,h=gray.size
        # Compare two-pixel neighbors without wrapping around borders.
        a=gray.crop((0,0,w-2,h-2))
        dx=ImageChops.difference(a,gray.crop((2,0,w,h-2)))
        dy=ImageChops.difference(a,gray.crop((0,2,w-2,h)))
        edges=ImageChops.lighter(dx,dy)
        empty=0
        for j in range(4):
            for i in range(4):
                t=edges.crop((i*(w-2)//4,j*(h-2)//4,(i+1)*(w-2)//4,(j+1)*(h-2)//4))
                empty+=sum(t.histogram()[14:])<.04*t.width*t.height
        rows.append(dict(name=name,frame=frame,quiet_tiles=empty,edge_fraction=sum(edges.histogram()[14:])/((w-2)*(h-2))))
    return dict(max_quiet_tiles=max(r['quiet_tiles'] for r in rows),samples=rows,scope='SDR edge distribution, 16 tiles per crop. Inspect geometry manually. Exclude intentional negative space.')
