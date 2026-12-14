function C = _matrm(A,B)
if size(A)(2) == size(B)(1)
    l1 = size(A)(1);
    l2 = size(A)(2);
    l3 = size(B)(2);
    C = zeros(l1,l3);
    for i = 1:l1
        for j = 1:l3
            for k = 1:l2
                C(i,j) += A(i,k)*B(k,j);
            end
        end
    end
end
