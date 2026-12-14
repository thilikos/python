function MeshTriangle(x,y,L)
if L==0
%fill(x,y,[1,0,1])
%fill(x,y,[rand,rand,rand])
%fill(x,y,'b')
fill(x,y,[rand,rand,rand])
else
    a = [(x(1)+x(2))/2 (x(2)+x(3))/2 (x(3)+x(1))/2];
    b = [(y(1)+y(2))/2 (y(2)+y(3))/2 (y(3)+y(1))/2];
    fill(a,b,[rand,rand,rand])
    drawnow
    MeshTriangle([x(1) a(1) a(3)],[y(1) b(1) b(3)],L-1)
    MeshTriangle([x(2) a(2) a(1)],[y(2) b(2) b(1)],L-1)
    MeshTriangle([x(3) a(3) a(2)],[y(3) b(3) b(2)],L-1)
end
