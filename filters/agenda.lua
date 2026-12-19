-- Build the agenda from the section dividers that are actually included.
--
--   ## Thinking in ABM {.section-slide agenda=": agent, environment, rules"}
--   ...
--   ::: {#agenda}
--   :::
--
-- Every header with class .section-slide becomes one bullet, "**Title**detail",
-- in document order. The optional `agenda` attribute supplies the detail,
-- including its own separator such as ": ..." or "：..." (Markdown allowed).
-- The empty #agenda div is replaced by that list, so the agenda always matches
-- the preset's include list, in any language.
local items = {}

local function collect(el)
  if el.classes:includes("section-slide") then
    local line = pandoc.List({ pandoc.Strong(el.content) })
    local detail = el.attributes["agenda"]
    if detail and detail ~= "" then
      local parsed = pandoc.read(detail, "markdown").blocks
      if #parsed > 0 then line:extend(parsed[1].content) end
    end
    items[#items + 1] = { pandoc.Plain(line) }
    el.attributes["agenda"] = nil
    return el
  end
end

local function fill(el)
  if el.identifier == "agenda" then
    el.content = { pandoc.BulletList(items) }
    return el
  end
end

return { { Header = collect }, { Div = fill } }
