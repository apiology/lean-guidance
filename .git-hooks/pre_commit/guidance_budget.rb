# frozen_string_literal: true

module Overcommit::Hook::PreCommit
  # Keep what every session loads under its budget (skills/slim/measure).
  class GuidanceBudget < Base
    def run
      result = execute(%w[skills/slim/measure --static --check])
      return :pass if result.success?

      [:fail, "#{result.stdout}Over budget: see the slim skill"]
    end
  end
end
