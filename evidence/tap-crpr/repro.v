module repro(input ck_a, input ck_b, input d, output q_same, output q_cross);
  wire a0, a1, b1, la, ca, xb, n0, ns, nx;
  BUFx4_ASAP7_75t_R t0 (.A(ck_a), .Y(a0));
  BUFx4_ASAP7_75t_R t1 (.A(a0), .Y(a1));
  BUFx4_ASAP7_75t_R tl (.A(a1), .Y(la));
  BUFx4_ASAP7_75t_R tc (.A(a1), .Y(ca));
  BUFx4_ASAP7_75t_R u0 (.A(ck_b), .Y(b1));
  BUFx4_ASAP7_75t_R u1 (.A(b1), .Y(xb));
  DFFHQNx1_ASAP7_75t_R f_l (.CLK(la), .D(d), .QN(n0));
  DFFHQNx1_ASAP7_75t_R f_s (.CLK(ca), .D(n0), .QN(q_same));
  DFFHQNx1_ASAP7_75t_R f_x (.CLK(xb), .D(n0), .QN(q_cross));
endmodule
