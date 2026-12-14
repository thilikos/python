function [A11,A12,A21,A22] = split(A);
l = size(A)(1);
A11 = A(1:l/2,1:l/2);
A12 = A(1:l/2,l/2+1:l);
A21 = A(l/2+1:l,1:l/2);
A22 = A(l/2+1:l,l/2+1:l);






