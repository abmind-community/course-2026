-- Give every heading with class .section-slide the MPG section background,
-- so slides only need:  ## Title {.section-slide}
local defaults = {
  ["background-image"] = "/assets/section_bg.png",
  ["background-size"] = "contain",
  ["background-position"] = "center",
}

function Header(el)
  if el.classes:includes("section-slide") then
    for k, v in pairs(defaults) do
      if el.attributes[k] == nil then el.attributes[k] = v end
    end
    return el
  end
end
