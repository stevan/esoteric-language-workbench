use v5.38;
use List::Util qw(max all);

my @rows = map { chomp; [split /,/, $_, -1] } <STDIN>;
my @columns = 0 .. $#{$rows[0]};
my (@width, @format);
for my $c (@columns) {
    $_->[$c] //= '' for @rows;
    $width[$c] = max map { length $_->[$c] } @rows;
    my $right = all { $_->[$c] =~ /^(-?[0-9]+)?$/ } @rows[1 .. $#rows];
    $format[$c] = '%' . ($right ? '' : '-') . $width[$c] . 's';
}
unshift @rows, shift(@rows), [map { '-' x $_ } @width];
for my $row (@rows) {
    my $line = sprintf join('  ', @format), @$row;
    $line =~ s/ +$//;
    say $line;
}
