use v5.38;

while (my $line = <STDIN>) {
    my ($board, $result, $n) = ('.' x 9, '', 0);
    for my $move (split ' ', $line) {
        $n++;
        if ($result) { $result = "move $n: the game is over"; last }
        if ($move < 1 || $move > 9) { $result = "move $n: $move is not a square"; last }
        if (substr($board, $move - 1, 1) ne '.') { $result = "move $n: $move is taken"; last }
        my $who = $n % 2 ? 'X' : 'O';
        substr($board, $move - 1, 1) = $who;
        if ($board =~ /^(?:...)*$who$who$who|$who..$who..$who|$who...$who...$who|^..$who.$who.$who/) { $result = "$who wins" }
        elsif ($board !~ /\./) { $result = 'a draw' }
    }
    say for $board =~ /.../g;
    say $result || 'not finished', "\n";
}
