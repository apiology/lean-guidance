require 'pathname'
require 'yaml'

module Overcommit::Hook::PreCommit
  # Keep skills under the skill-authoring limits. Only new or changed text is
  # held to them, so an edit to an already-oversized skill is not blocked
  # unless it makes things worse.
  class SkillSize < Base
    MAX_DESCRIPTION = 150
    MAX_BODY = 3_000

    def run
      applicable_files.flat_map do |file|
        problems(file)
      rescue Psych::Exception => e
        [error(file, "frontmatter is not valid YAML: #{e.message}")]
      end
    end

    private

    def problems(file)
      now = parts(File.read(file))
      before = parts(previous(file)) rescue { description: '', body: '' }
      messages = []

      if now[:description].size > MAX_DESCRIPTION && now[:description] != before[:description]
        messages << error(file, "description is #{now[:description].size} chars; limit #{MAX_DESCRIPTION}")
      end

      if now[:body].size > MAX_BODY && now[:body].size > before[:body].size
        messages << error(file, "body is #{now[:body].size} chars and grew; limit #{MAX_BODY}")
      end

      messages
    end

    # The committed version, or "" for a new file.
    def previous(file)
      path = Pathname(file).relative_path_from(Pathname(Overcommit::Utils.repo_root))
      result = execute(%w[git show], args: ["HEAD:#{path}"])
      result.success? ? result.stdout : ''
    end

    def parts(text)
      frontmatter = text[/\A---\n(.*?)\n---\n/m, 1]
      fields = frontmatter ? YAML.safe_load(frontmatter) || {} : {}
      { description: fields['description'].to_s, body: frontmatter ? text.sub(/\A---\n.*?\n---\n/m, '') : text }
    end

    def error(file, text)
      Overcommit::Hook::Message.new(:error, file, nil, "#{text} (see the skill-authoring skill)")
    end
  end
end
