use v5.38;

my @names = qw(January February March April May June July August September October November December);

sub leap ($year) { ($year % 4 == 0 && $year % 100 != 0) || $year % 400 == 0 }

sub days ($month, $year) {
    return 29 if $month == 2 && leap($year);
    return (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[$month - 1];
}

while (my $line = <STDIN>) {
    my ($month, $year) = split ' ', $line;
    if ($month < 1 || $month > 12) {
        say "no month $month\n";
        next;
    }
    # Every four years a day, but for the centuries.
    my $y = $year - 1;
    my $day = 365 * $y + int($y / 4) - int($y / 100) + int($y / 400);
    $day += days($_, $year) for 1 .. $month - 1;
    say "$names[$month - 1] $year";
    say 'Mo Tu We Th Fr Sa Su';
    my @cells = (('  ') x ($day % 7), map { sprintf '%2d', $_ } 1 .. days($month, $year));
    say join ' ', splice @cells, 0, 7 while @cells;
    say '';
}
