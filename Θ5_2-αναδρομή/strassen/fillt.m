function X = fillt(A);
l = size(A)(1);
r = 2^(ceil(log2(l)));
X = zeros(r);
X(1:l,1:l) = A;


