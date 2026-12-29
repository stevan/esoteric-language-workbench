use v5.38;
use List::Util qw(sum);

my (@numbers, $skipped);
while (my $line = <STDIN>) {
    if ($line =~ /^\s*(-?[0-9]+(?:\.[0-9]+)?)\s*$/) { push @numbers, $1 }
    else { $skipped++ }
}
@numbers = sort { $a <=> $b } @numbers;
my $mean = sum(@numbers) / @numbers;
my $middle = int(@numbers / 2);
my $median = @numbers % 2 ? $numbers[$middle] : ($numbers[$middle - 1] + $numbers[$middle]) / 2;
say scalar(@numbers), " measurements, $skipped lines skipped";
printf "%-10s%8.2f\n", @$_ for
    [smallest => $numbers[0]], [largest => $numbers[-1]], [mean => $mean], [median => $median],
    [deviation => sqrt(sum(map { ($_ - $mean) ** 2 } @numbers) / @numbers)];
