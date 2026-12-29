use v5.38;

my $file = 'to-do.txt';

sub load {
    return if !-e $file;
    open my $in, '<', $file or die "$file: $!";
    chomp(my @items = <$in>);
    return @items;
}

sub save (@items) {
    open my $out, '>', $file or die "$file: $!";
    say $out $_ for @items;
    close $out or die "$file: $!";
}

while (my $line = <STDIN>) {
    chomp $line;
    my @items = load();
    if ($line =~ /^add (.+)/) {
        save(@items, $1);
        say 'added ', @items + 1, ": $1";
    }
    elsif ($line =~ /^(done|first) (.+)/) {
        my ($verb, $n) = ($1, $2);
        if ($n < 1 || $n > @items) { say "there is no $n"; next }
        my ($item) = splice @items, $n - 1, 1;
        unshift @items, $item if $verb eq 'first';
        save(@items);
        say "$verb: $item";
    }
    elsif ($line eq 'list') {
        say $_ + 1, ". $items[$_]" for keys @items;
        say 'nothing to do' if !@items;
    }
    else { say "what is $line?" }
}
