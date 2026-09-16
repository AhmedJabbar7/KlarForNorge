export type Json =
  | string
  | number
  | boolean
  | null
  | { [key: string]: Json | undefined }
  | Json[];

export type LocalizedString = {
  no: string;
  en?: string;
};

export type Database = {
  public: {
    Tables: {
      profiles: {
        Row: {
          id: string;
          display_name: string | null;
          locale: "no" | "en";
          role: "user" | "admin";
          exam_id: "social-studies" | "citizenship";
          exam_date: string | null;
          created_at: string;
          updated_at: string;
        };
        Insert: {
          id: string;
          display_name?: string | null;
          locale?: "no" | "en";
          role?: "user" | "admin";
          exam_id?: "social-studies" | "citizenship";
          exam_date?: string | null;
          created_at?: string;
          updated_at?: string;
        };
        Update: {
          id?: string;
          display_name?: string | null;
          locale?: "no" | "en";
          role?: "user" | "admin";
          exam_id?: "social-studies" | "citizenship";
          exam_date?: string | null;
          created_at?: string;
          updated_at?: string;
        };
        Relationships: [];
      };
      entitlements: {
        Row: {
          id: string;
          user_id: string;
          plan: "days_10" | "days_30" | "exam_package" | "comp";
          stripe_customer_id: string | null;
          stripe_checkout_session_id: string | null;
          starts_at: string;
          access_until: string;
          created_at: string;
        };
        Insert: {
          id?: string;
          user_id: string;
          plan: "days_10" | "days_30" | "exam_package" | "comp";
          stripe_customer_id?: string | null;
          stripe_checkout_session_id?: string | null;
          starts_at?: string;
          access_until: string;
          created_at?: string;
        };
        Update: {
          id?: string;
          user_id?: string;
          plan?: "days_10" | "days_30" | "exam_package" | "comp";
          stripe_customer_id?: string | null;
          stripe_checkout_session_id?: string | null;
          starts_at?: string;
          access_until?: string;
          created_at?: string;
        };
        Relationships: [];
      };
      topics: {
        Row: {
          id: string;
          category_id: string;
          title: LocalizedString;
          summary: LocalizedString;
          body_markdown: LocalizedString;
          official_url: string;
          sources: Json;
          last_verified: string | null;
          status: "draft" | "published";
          created_at: string;
          updated_at: string;
        };
        Insert: {
          id: string;
          category_id: string;
          title: LocalizedString;
          summary: LocalizedString;
          body_markdown: LocalizedString;
          official_url?: string;
          sources?: Json;
          last_verified?: string | null;
          status?: "draft" | "published";
          created_at?: string;
          updated_at?: string;
        };
        Update: {
          id?: string;
          category_id?: string;
          title?: LocalizedString;
          summary?: LocalizedString;
          body_markdown?: LocalizedString;
          official_url?: string;
          sources?: Json;
          last_verified?: string | null;
          status?: "draft" | "published";
          created_at?: string;
          updated_at?: string;
        };
        Relationships: [];
      };
      questions: {
        Row: {
          id: string;
          topic_id: string;
          stem: LocalizedString;
          options: Json;
          correct_option_id: string;
          explanation: LocalizedString;
          status: "draft" | "published" | "retired";
          created_at: string;
          updated_at: string;
        };
        Insert: {
          id: string;
          topic_id: string;
          stem: LocalizedString;
          options: Json;
          correct_option_id: string;
          explanation: LocalizedString;
          status?: "draft" | "published" | "retired";
          created_at?: string;
          updated_at?: string;
        };
        Update: {
          id?: string;
          topic_id?: string;
          stem?: LocalizedString;
          options?: Json;
          correct_option_id?: string;
          explanation?: LocalizedString;
          status?: "draft" | "published" | "retired";
          created_at?: string;
          updated_at?: string;
        };
        Relationships: [];
      };
      mocks: {
        Row: {
          id: string;
          exam: "social-studies" | "citizenship";
          title: LocalizedString;
          is_demo: boolean;
          duration_minutes: number;
          passing_score: number;
          question_ids: string[];
          status: "draft" | "published";
          created_at: string;
          updated_at: string;
        };
        Insert: {
          id: string;
          exam: "social-studies" | "citizenship";
          title: LocalizedString;
          is_demo?: boolean;
          duration_minutes: number;
          passing_score: number;
          question_ids: string[];
          status?: "draft" | "published";
          created_at?: string;
          updated_at?: string;
        };
        Update: {
          id?: string;
          exam?: "social-studies" | "citizenship";
          title?: LocalizedString;
          is_demo?: boolean;
          duration_minutes?: number;
          passing_score?: number;
          question_ids?: string[];
          status?: "draft" | "published";
          created_at?: string;
          updated_at?: string;
        };
        Relationships: [];
      };
      topic_progress: {
        Row: {
          user_id: string;
          topic_id: string;
          status: "not_started" | "in_progress" | "done";
          updated_at: string;
        };
        Insert: {
          user_id: string;
          topic_id: string;
          status?: "not_started" | "in_progress" | "done";
          updated_at?: string;
        };
        Update: {
          user_id?: string;
          topic_id?: string;
          status?: "not_started" | "in_progress" | "done";
          updated_at?: string;
        };
        Relationships: [];
      };
      practice_stats: {
        Row: {
          user_id: string;
          topic_id: string;
          answered: number;
          correct: number;
          updated_at: string;
        };
        Insert: {
          user_id: string;
          topic_id: string;
          answered?: number;
          correct?: number;
          updated_at?: string;
        };
        Update: {
          user_id?: string;
          topic_id?: string;
          answered?: number;
          correct?: number;
          updated_at?: string;
        };
        Relationships: [];
      };
      mock_attempts: {
        Row: {
          id: string;
          user_id: string;
          mock_id: string;
          score: number;
          correct_count: number;
          total_questions: number;
          answers: Json;
          completed_at: string;
        };
        Insert: {
          id?: string;
          user_id: string;
          mock_id: string;
          score: number;
          correct_count: number;
          total_questions: number;
          answers?: Json;
          completed_at?: string;
        };
        Update: {
          id?: string;
          user_id?: string;
          mock_id?: string;
          score?: number;
          correct_count?: number;
          total_questions?: number;
          answers?: Json;
          completed_at?: string;
        };
        Relationships: [];
      };
    };
    Views: Record<string, never>;
    Functions: {
      is_paid: {
        Args: { uid: string };
        Returns: boolean;
      };
      is_admin: {
        Args: Record<string, never>;
        Returns: boolean;
      };
    };
    Enums: Record<string, never>;
    CompositeTypes: Record<string, never>;
  };
};
