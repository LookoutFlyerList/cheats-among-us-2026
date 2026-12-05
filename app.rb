# frozen_string_literal: true

module Cheats
  BUILD = 'mbs4-dc487c'
  SCORES = { "core" => 6, "utils" => 2, "misc" => 2 }.freeze

  def self.hot
    SCORES.select { |_key, value| value >= 4 }.keys.sort
  end
end

puts Cheats::BUILD if $PROGRAM_NAME == __FILE__
# page-mbs4-dc487c
