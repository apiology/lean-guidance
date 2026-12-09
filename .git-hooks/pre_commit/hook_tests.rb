# frozen_string_literal: true

module Overcommit::Hook::PreCommit
  # Run each hooks/*-test.py; a hook ships with its test.
  class HookTests < Base
    def run
      failures = Dir["{guidance,examples/guidance}/hooks/*-test.py"].sort.filter_map do |test|
        result = execute(["python3", test])
        "#{test}:\n#{result.stdout}#{result.stderr}" unless result.success?
      end
      failures.empty? ? :pass : [:fail, failures.join("\n")]
    end
  end
end
