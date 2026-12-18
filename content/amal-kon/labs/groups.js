// small group library shared by the labs (copied into each widget by make.py)
var G=(function(){
 function mul(a,b){return b.map(function(i){return a[i]})}
 function key(a){return a.join(",")}
 function gen(g){var e=g[0].map(function(_,i){return i}),S=[e],H={};H[key(e)]=1;for(var i=0;i<S.length;i++)g.forEach(function(h){var y=mul(S[i],h);if(!H[key(y)]){H[key(y)]=1;S.push(y)}});return S}
 function from(list,name){var ix={};list.forEach(function(a,i){ix[key(a)]=i});var n=list.length,t=[];for(var i=0;i<n;i++){t.push([]);for(var j=0;j<n;j++)t[i].push(ix[key(mul(list[i],list[j]))])}return{n:n,t:t,names:list.map(name)}}
 function Z(n){var t=[],N=[];for(var i=0;i<n;i++){t.push([]);N.push(""+i);for(var j=0;j<n;j++)t[i].push((i+j)%n)}return{n:n,t:t,names:N}}
 function ZZ(a,b){var t=[],N=[];for(var i=0;i<a*b;i++){t.push([]);N.push(Math.floor(i/b)+""+i%b);for(var j=0;j<a*b;j++)t[i].push((Math.floor(i/b)+Math.floor(j/b))%a*b+(i%b+j%b)%b)}return{n:a*b,t:t,names:N}}
 var sup=["","","²","³","⁴","⁵"];
 function D(n,r){r=r||"ρ";var L=[],N=[];for(var f=0;f<2;f++)for(var k=0;k<n;k++){var p=[];for(var i=0;i<n;i++)p.push(((f?-i:i)+k+n)%n);L.push(p);N.push((k?r+sup[k]:"")+(f?"s":"")||"e")}var i=0;return from(L,function(){return N[i++]})}
 function cyc(p){var o="",seen={};p.forEach(function(_,i){if(seen[i]||p[i]===i)return;var c=[],j=i;while(!seen[j]){seen[j]=1;c.push(j+1);j=p[j]}o+="("+c.join(" ")+")"});return o||"e"}
 function A4(){return from(gen([[1,2,0,3],[1,0,3,2]]),cyc)}
 function Q8(){var L=gen([[1,2,3,0,5,6,7,4],[4,7,6,5,2,1,0,3]]),i=L[1];var I=[1,2,3,0,5,6,7,4],J=[4,7,6,5,2,1,0,3],m=mul(I,I),e=[0,1,2,3,4,5,6,7],K=mul(I,J),q=[e,m,I,mul(m,I),J,mul(m,J),K,mul(m,K)],N=["1","−1","i","−i","j","−j","k","−k"],c=0;return from(q,function(){return N[c++]})}
 function e(g){for(var i=0;i<g.n;i++)if(g.t[i][i]===i)return i}
 function inv(g,a){return g.t[a].indexOf(e(g))}
 function ord(g,a){var k=1,x=a,o=e(g);while(x!==o){x=g.t[x][a];k++}return k}
 function span(g,l){var S=[e(g)],H={};H[S[0]]=1;for(var i=0;i<S.length;i++)l.forEach(function(h){var y=g.t[S[i]][h];if(!H[y]){H[y]=1;S.push(y)}});return S.sort(function(a,b){return a-b})}
 function subs(g){var H={},L=[];function add(l){var s=span(g,l),k=s.join();if(!H[k]){H[k]=1;L.push(s)}}for(var a=0;a<g.n;a++)add([a]);for(var i=0;i<L.length;i++)for(a=0;a<g.n;a++)if(L[i].indexOf(a)<0)add(L[i].concat([a]));return L.sort(function(a,b){return a.length-b.length})}
 function left(g,H,a){return H.map(function(h){return g.t[a][h]})}
 function right(g,H,a){return H.map(function(h){return g.t[h][a]})}
 function normal(g,H){for(var a=0;a<g.n;a++){var l=left(g,H,a);if(!right(g,H,a).every(function(x){return l.indexOf(x)>=0}))return false}return true}
 function classes(g){var seen={},o=[];for(var a=0;a<g.n;a++)if(!seen[a]){var c=[];for(var x=0;x<g.n;x++){var y=g.t[g.t[x][a]][inv(g,x)];if(!seen[y]){seen[y]=1;c.push(y)}}o.push(c)}return o}
 function center(g){var o=[];for(var a=0;a<g.n;a++){for(var b=0;b<g.n;b++)if(g.t[a][b]!==g.t[b][a])break;if(b===g.n)o.push(a)}return o}
 var LIST={"Z4":["چرخش‌های مربع (Z₄)",function(){return Z(4)}],"V":["گروه کلاین",function(){var g=ZZ(2,2);g.names=["e","a","b","c"];return g}],"Z6":["Z₆",function(){return Z(6)}],"S3":["حرکت‌های مثلث (D₃)",function(){return D(3,"r")}],"Z8":["Z₈",function(){return Z(8)}],"Z42":["Z₄×Z₂",function(){return ZZ(4,2)}],"D4":["حرکت‌های مربع (D₄)",function(){return D(4)}],"Q8":["چهارگان‌ها (Q₈)",Q8],"Z12":["Z₁₂",function(){return Z(12)}],"D6":["حرکت‌های شش‌ضلعی (D₆)",function(){return D(6)}],"A4":["جایگشت‌های زوج چهار حرف (A₄)",A4]};
 return{mul:mul,cyc:cyc,e:e,inv:inv,ord:ord,span:span,subs:subs,left:left,normal:normal,classes:classes,center:center,LIST:LIST,options:function(v){return Object.keys(LIST).map(function(k){return'<option value="'+k+'"'+(k===v?" selected":"")+">"+LIST[k][0]+"</option>"}).join("")},get:function(k){return LIST[k][1]()}}
})();
var PAL=["#fbeec2","#cfe3dc","#d3dcf0","#f3d0c8","#e4d5ee","#d9e7b8","#ffd9a8","#c9e6f2","#ecd0dd","#dcd3c0","#c8ddc0","#d5d5d5"];
function tableHtml(g,colour,order){order=order||g.names.map(function(_,i){return i});var h='<div class="tw"><table class="ct"><tr><th></th>'+order.map(function(j){return"<th>"+g.names[j]+"</th>"}).join("")+"</tr>";order.forEach(function(i){h+="<tr><th>"+g.names[i]+"</th>"+order.map(function(j){var k=g.t[i][j];return'<td style="background:'+colour(k)+'">'+g.names[k]+"</td>"}).join("")+"</tr>"});return h+"</table></div>"}
function setOf(g,l){return'<bdi class="set">{'+l.map(function(a){return g.names[a]}).join(", ")+"}</bdi>"}
