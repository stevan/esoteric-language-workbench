use v5.38;

while (my $line = <STDIN>) {
    chomp $line;
    my ($verb, $text) = split / /, $line, 2;
    if ($verb eq 'pack') {
        $text =~ s/((.)\g2*)/length($1) . $2/ge;
    }
    elsif ($text =~ /^(?:[1-9][0-9]*[^0-9])+$/) {
        $text =~ s/([0-9]+)(.)/$2 x $1/ge;
    }
    else {
        $text = 'not packed';
    }
    say "$line -> $text";
}
