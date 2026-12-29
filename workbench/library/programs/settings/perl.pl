use v5.38;

my (%setting, $section);
while (my $line = <STDIN>) {
    $line =~ s/^\s+|\s+$//g;
    last if $line eq '---';
    next if $line eq '' || $line =~ /^#/;
    if ($line =~ /^\[(.*)\]$/) { $section = $1 }
    elsif (defined $section && $line =~ /^([^=]*[^=\s])\s*=\s*(.*)$/) { $setting{"$section.$1"} = $2 }
    else { say "line $.: not understood" }
}
while (my $line = <STDIN>) {
    $line =~ s/^\s+|\s+$//g;
    my ($name, $default) = split / or /, $line, 2;
    my $value = $setting{$name} // $default;
    say $name, ' is ',
        !defined $value                ? 'not set'
        : $value =~ /^(on|yes|true)$/  ? 'on'
        : $value =~ /^(off|no|false)$/ ? 'off'
        : $value =~ /^[0-9]+$/         ? "the number $value"
        :                                qq("$value");
}
