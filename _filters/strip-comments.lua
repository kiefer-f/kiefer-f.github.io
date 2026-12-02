-- Remove HTML comments from rendered pages. Source comments hold private working notes
-- (confidentiality rules, permissions still to ask for) that must never reach the published HTML.
local function strip(el)
  if el.format:match("html") then
    local text = el.text:gsub("<!%-%-.-%-%->", "")
    if text:match("^%s*$") then return {} end
    el.text = text
    return el
  end
end

return { { RawBlock = strip, RawInline = strip } }
