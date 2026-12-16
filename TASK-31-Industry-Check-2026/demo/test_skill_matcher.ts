import assert from "node:assert/strict";
import test from "node:test";
import { analyzeSkillGap } from "./skill_matcher.ts";

test("analyzeSkillGap computes matched, missing, and percentage accurately", () => {
  const report = analyzeSkillGap(["python", "SQL", "Git"], {
    company: "SampleTech",
    role: "AI Backend Developer",
    requiredSkills: ["Python", "SQL", "RAG", "Docker"],
  });

  assert.equal(report.company, "SampleTech");
  assert.deepEqual(report.matchedSkills, ["Python", "SQL"]);
  assert.deepEqual(report.missingSkills, ["RAG", "Docker"]);
  assert.equal(report.matchPercent, 50.0);
});

test("analyzeSkillGap handles empty candidate skills and throws on empty job skills", () => {
  const zeroReport = analyzeSkillGap([], {
    company: "SampleTech",
    role: "AI Engineer",
    requiredSkills: ["Python", "RAG"],
  });
  assert.equal(zeroReport.matchPercent, 0);

  assert.throws(
    () =>
      analyzeSkillGap(["Python"], {
        company: "Broken",
        role: "Empty",
        requiredSkills: [],
      }),
    /at least one required skill/
  );
});
