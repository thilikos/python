function C = _recmultS(A,B);
if 0 == abs(size(A)(1)-size(A)(2))+...
     abs(size(A)(2)-size(B)(1))+...
     abs(size(B)(1)-size(B)(2))
    n = size(A)(1);
    A = fillt(A);
    B = fillt(B);
    C = multRS(A,B);
    C = C(1:n,1:n);
end


