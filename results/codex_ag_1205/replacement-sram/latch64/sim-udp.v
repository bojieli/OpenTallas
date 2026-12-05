primitive altos_latch (q, v, clk, d);
	output q;
	reg q;
	input v, clk, d;

	table
		* ? ? : ? : x;
		? 1 0 : ? : 0;
		? 1 1 : ? : 1;
		? x 0 : 0 : -;
		? x 1 : 1 : -;
		? 0 ? : ? : -;
	endtable
endprimitive
// Functional path of the RVT TT cells. Specify delays and timing notifiers are disabled.
module DLLx1_ASAP7_75t_R(input CLK,D, output Q);
  wire open; not (open, CLK); altos_latch latch(Q, 1'b0, open, D);
endmodule
module DHLx1_ASAP7_75t_R(input CLK,D, output Q);
  altos_latch latch(Q, 1'b0, CLK, D);
endmodule
