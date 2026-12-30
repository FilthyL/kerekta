// pixel sculptor: solid forms are lit once, snapped to a short ramp, then cleaned
function Sculpt(W,H){
  const N=W*H,z=new Float32Array(N).fill(-1e9),nx=new Float32Array(N),ny=new Float32Array(N),nz=new Float32Array(N),mat=new Array(N).fill(''),fix=new Int8Array(N).fill(-1),ov=new Array(N).fill('');
  const S={W,H,ball(x,y,d,r,m,sq=1){for(let j=Math.floor(y-r*sq);j<=y+r*sq;j++)for(let i=Math.floor(x-r);i<=x+r;i++){if(i<0||j<0||i>=W||j>=H)continue;const a=(i+.5-x)/r,b=(j+.5-y)/(r*sq),q=a*a+b*b;if(q>1)continue;const c=Math.sqrt(1-q),k=j*W+i,D=d+c*r;if(D>z[k]){z[k]=D;nx[k]=a;ny[k]=b;nz[k]=c;mat[k]=m;fix[k]=-1;ov[k]=''}}},
  limb(p,m,n=10){const o=[];for(let i=0;i<p.length-1;i++){const a=p[i-1]||p[i],b=p[i],c=p[i+1],d=p[i+2]||c;for(let j=0;j<n;j++){const t=j/n,f=q=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t*t*t);o.push([f(0),f(1),b[2]+(c[2]-b[2])*t,b[3]+(c[3]-b[3])*t])}}o.push(p.at(-1));o.forEach(q=>S.ball(q[0],q[1],q[2],Math.max(.7,q[3]),m));return o},
  flat(p,d,m,t){const ys=p.map(a=>a[1]);for(let j=Math.floor(Math.min(...ys));j<=Math.max(...ys);j++)for(let i=0;i<W;i++){let c=0;const X=i+.5,Y=j+.5;for(let a=0,b=p.length-1;a<p.length;b=a++)if(p[a][1]>Y!==p[b][1]>Y&&X<(p[b][0]-p[a][0])*(Y-p[a][1])/(p[b][1]-p[a][1])+p[a][0])c^=1;const k=j*W+i;if(c&&j>=0&&j<H&&d>z[k]){z[k]=d;mat[k]=m;fix[k]=t;ov[k]='';nx[k]=ny[k]=0;nz[k]=1}}},
  stamp(x,y,rows,key){rows.forEach((r,j)=>[...r].forEach((c,i)=>{if(c===' '||c==='.')return;const X=Math.round(x)+i,Y=Math.round(y)+j;if(X<0||Y<0||X>=W||Y>=H)return;const k=Y*W+X;ov[k]=key[c]||c;z[k]=Math.max(z[k],900);if(!mat[k])mat[k]='ink'}))},
  bake(R,ink,L=[-.42,-.66,.62]){
    const T=new Int8Array(N).fill(-1);
    for(let k=0;k<N;k++)if(mat[k]){if(fix[k]>=0){T[k]=fix[k];continue}const n=R[mat[k]].length,l=nx[k]*L[0]+ny[k]*L[1]+nz[k]*L[2];let t=l>.93?n-1:l>.42?n-2:l>-.02?n-3:n-4;const x=k%W;
      // something close in front, up toward the light, throws a shadow
      for(let s=1;s<4;s++){const q=k-W*s-s;if(x>=s&&q>=0&&mat[q]&&z[q]>z[k]+3.2&&z[q]<800){t--;break}}T[k]=Math.max(0,Math.min(n-1,t))}
    for(let pass=0;pass<2;pass++){const C=T.slice();for(let k=W;k<N-W;k++){if(C[k]<0||ov[k]||fix[k]>=0)continue;const m=mat[k],nb=[k-1,k+1,k-W,k+W].filter(q=>mat[q]===m&&C[q]>=0);if(nb.length<3)continue;const same=nb.filter(q=>C[q]===C[k]).length;if(same<2){const v=nb.map(q=>C[q]).sort((a,b)=>a-b);T[k]=v[v.length>>1]}}}
    const out=new Array(N).fill(null);
    for(let k=0;k<N;k++){const x=k%W,y=k/W|0;if(ov[k]){out[k]=ov[k];continue}
      if(mat[k]){let c=R[mat[k]][T[k]];if(fix[k]<0)for(const q of[x?k-1:-1,x<W-1?k+1:-1,k-W,k+W])if(q>=0&&q<N&&mat[q]&&z[q]>z[k]+5.5&&z[q]<800&&mat[q]!=='ink'){c=R[mat[k]][0];break}out[k]=c}
      else for(const q of[x?k-1:-1,x<W-1?k+1:-1,k-W,k+W])if(q>=0&&q<N&&mat[q]&&mat[q]!=='ink'){out[k]=ink;break}}
    return out}};return S}
