# frozen_string_literal: true

module Overcommit::Hook::PreCommit
  # Refuse staged text matching a term you never want published: your
  # name, email, employer, private repo or project names, account IDs.
  # The terms live in .git/info/private-terms, one case-insensitive
  # regex per line, so the list itself is never committed.
  class PrivateTerms < Base
    def run
      terms = File.join(git_common_dir, "info", "private-terms")
      unless File.exist?(terms)
        return [:fail, "Missing #{terms}: list one regex per line of " \
                       "what must never be published (see README)"]
      end

      patterns = File.readlines(terms, chomp: true)
                     .reject { |l| l.strip.empty? || l.start_with?("#") }
                     .map { |l| Regexp.new(l, Regexp::IGNORECASE) }
      messages = applicable_files.flat_map do |file|
        next [] unless File.file?(file)

        File.foreach(file).with_index(1).filter_map do |line, n|
          hit = patterns.find { |p| line.scrub.match?(p) }
          Overcommit::Hook::Message.new(:error, file, n, "#{file}:#{n}: matches a private term") if hit
        end
      end
      messages += path_hits(patterns)
      messages
    end

    private

    def git_common_dir
      execute(%w[git rev-parse --path-format=absolute --git-common-dir]).stdout.strip
    end

    # Staged paths can leak too, such as a file named after a client.
    # Only the part inside the repo is published, so only it is checked.
    def path_hits(patterns)
      root = "#{Overcommit::Utils.repo_root}/"
      applicable_files.filter_map do |file|
        next unless patterns.any? { |p| file.delete_prefix(root).match?(p) }

        Overcommit::Hook::Message.new(:error, file, nil, "#{file}: path matches a private term")
      end
    end
  end
end
