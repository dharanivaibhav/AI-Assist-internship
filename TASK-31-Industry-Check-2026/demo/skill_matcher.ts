/**
 * TypeScript Demonstration: Skill-Gap Analyzer for 2026 AI Developer Roles (Task 31)
 *
 * Uses TypeScript interfaces, type aliases, and strict array/object typing,
 * executed natively on Node.js v24.11.1.
 */

export interface JobRoleRequirement {
  company: string;
  role: string;
  requiredSkills: string[];
}

export interface GapAnalysisReport {
  company: string;
  role: string;
  matchedSkills: string[];
  missingSkills: string[];
  matchPercent: number;
}

export function analyzeSkillGap(
  candidateSkills: readonly string[],
  job: JobRoleRequirement
): GapAnalysisReport {
  if (!job || !Array.isArray(job.requiredSkills) || job.requiredSkills.length === 0) {
    throw new Error("Job requirement must include at least one required skill.");
  }

  const normalizedCandidate = new Set(
    candidateSkills.map((skill) => skill.trim().toLowerCase()).filter(Boolean)
  );

  const matchedSkills: string[] = [];
  const missingSkills: string[] = [];

  for (const skill of job.requiredSkills) {
    const cleanSkill = skill.trim();
    if (normalizedCandidate.has(cleanSkill.toLowerCase())) {
      matchedSkills.push(cleanSkill);
    } else {
      missingSkills.push(cleanSkill);
    }
  }

  const matchPercent = Number(
    ((matchedSkills.length / job.requiredSkills.length) * 100).toFixed(1)
  );

  return {
    company: job.company,
    role: job.role,
    matchedSkills,
    missingSkills,
    matchPercent,
  };
}

if (import.meta.main) {
  const myInternshipSkills: string[] = [
    "Python",
    "Java",
    "C",
    "HTML",
    "CSS",
    "JavaScript",
    "Git",
    "GitHub",
    "AI Coding Assistants",
    "Unit Testing",
    "Debugging",
  ];

  const sampleRoles: JobRoleRequirement[] = [
    {
      company: "HCLTech",
      role: "Generative AI Developer",
      requiredSkills: ["Python", "Gen AI", "Agentic AI", "RAG", "LLMs"],
    },
    {
      company: "Rohde & Schwarz",
      role: "AI Engineer",
      requiredSkills: ["Python", "Docker", "SQL", "Generative AI"],
    },
  ];

  console.log("=== TypeScript Skill-Gap Demo (Node.js Native TS) ===");
  for (const role of sampleRoles) {
    const report = analyzeSkillGap(myInternshipSkills, role);
    console.log(
      `${report.company} - ${report.role}: ${report.matchPercent}% match | Matched: [${report.matchedSkills.join(", ")}] | To Learn: [${report.missingSkills.join(", ")}]`
    );
  }
}
