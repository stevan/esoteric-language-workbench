use v5.38;
use List::Util qw(sum min max);

my ($best, $top, $passed, $everyone) = ('', -1, 0, 0);
while (my $line = <STDIN>) {
    chomp $line;
    my ($name, $rest) = split /:/, $line;
    my @scores = split ' ', $rest // '';
    $everyone++;
    if (!@scores) {
        printf "%-6sno scores\n", $name;
        next;
    }
    my $average = sum(@scores) / @scores;
    my $grade = $average >= 90 ? 'A' : $average >= 80 ? 'B' : $average >= 70 ? 'C' : $average >= 60 ? 'D' : 'F';
    my $ok = $grade ne 'F' && min(@scores) >= 40;
    $passed++ if $ok;
    ($best, $top) = ($name, $average) if $average > $top;
    printf "%-6s%6.1f%4d%4d %s %s\n", $name, $average, min(@scores), max(@scores), $grade, $ok ? 'pass' : 'fail';
}
say "best: $best";
say "$passed of $everyone passed";
